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

    prompt = (
        "You are generating a frontend web application file.\n\n"
        f"File path: {current_task.filepath}\n\n"
        "RULES:\n"
        "- Generate ONLY HTML, CSS, or JavaScript depending on the file.\n"
        "- Do NOT explain anything.\n"
        "- Output ONLY the file content.\n\n"
        "Now generate the full file content."
    )

    # 🔥 Single LLM call (deterministic)
    content = llm.invoke(prompt).content

    # 🔥 Correct tool usage (THIS FIX)
    write_file.run({
        "path": current_task.filepath,
        "content": content
    })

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
    lambda s: "END"
    if s.get("coder_state") and
       s["coder_state"].current_step_idx >= len(
           s["coder_state"].task_plan.implementation_steps
       )
    else "coder",
    {"END": END, "coder": "coder"}
)

graph.set_entry_point("planner")
agent = graph.compile()















