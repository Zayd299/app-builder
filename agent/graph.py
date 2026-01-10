import os
from langchain_groq.chat_models import ChatGroq
from langchain_core.globals import set_verbose, set_debug
from langgraph.constants import END
from langgraph.graph import StateGraph
from langgraph.prebuilt import create_react_agent

from agent.prompts import *
from agent.states import *
from agent.tools import write_file, read_file, get_current_directory, list_files

# --- STREAMLIT + LOCAL COMPATIBLE SECRET LOADING ---
try:
    import streamlit as st
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

set_debug(False)
set_verbose(False)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

def planner_agent(state: dict) -> dict:
    user_prompt = state["user_prompt"]
    resp = llm.with_structured_output(Plan).invoke(
        planner_prompt(user_prompt)
    )
    if resp is None:
        raise ValueError("Planner did not return a valid response.")
    return {"plan": resp}

def architect_agent(state: dict) -> dict:
    plan: Plan = state["plan"]
    resp = llm.with_structured_output(TaskPlan).invoke(
        architect_prompt(plan=plan.model_dump_json())
    )
    if resp is None:
        raise ValueError("Architect failed.")
    resp.plan = plan
    return {"task_plan": resp}

def coder_agent(state: dict) -> dict:
    coder_state: CoderState = state.get("coder_state")

    if coder_state is None:
        coder_state = CoderState(
            task_plan=state["task_plan"],
            current_step_idx=0
        )

    steps = coder_state.task_plan.implementation_steps

    if coder_state.current_step_idx >= len(steps):
        return {"coder_state": coder_state, "status": "DONE"}

    current_task = steps[coder_state.current_step_idx]

    try:
        existing_content = read_file.run(current_task.filepath)[:2000]
    except Exception:
        existing_content = ""

    react_agent = create_react_agent(
        llm,
        [read_file, write_file, list_files, get_current_directory]
    )

    react_agent.invoke(
        {
            "messages": [
                {"role": "system", "content": coder_system_prompt()},
                {
                    "role": "user",
                    "content": (
                        "You are writing a single code file.\n\n"
                        f"File path: {current_task.filepath}\n\n"
                        "CRITICAL TOOL RULES:\n"
                        "- You MUST call the tool write_file.\n"
                        "- The tool call MUST be valid JSON.\n"
                        "- The JSON MUST contain BOTH keys: path and content.\n"
                        "- NEVER call write_file with only the path.\n"
                        "- Example (this is ONLY an example):\n"
                        "  write_file({\"path\": \"index.html\", \"content\": \"<html>...</html>\"})\n"
                        "- Do NOT explain anything.\n\n"
                        "Now generate the COMPLETE file content and save it using write_file."
                    )
                }
            ]
        },
        {"recursion_limit": 1}
    )

    coder_state.current_step_idx += 1

    if coder_state.current_step_idx >= len(steps):
        return {"coder_state": coder_state, "status": "DONE"}

    return {"coder_state": coder_state}




graph = StateGraph(dict)
graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

graph.add_edge("planner", "architect")
graph.add_edge("architect", "coder")
graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {"END": END, "coder": "coder"}
)

graph.set_entry_point("planner")
agent = graph.compile()











