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

    return {
        "plan": resp,
        "user_prompt": user_prompt  # ✅ pass through
    }

def architect_agent(state: dict) -> dict:
    plan = state["plan"]

    resp = llm.with_structured_output(TaskPlan).invoke(
        architect_prompt(plan=plan.model_dump_json())
    )

    resp.plan = plan

    return {
        "task_plan": resp,
        "user_prompt": state["user_prompt"]  # ✅ pass through
    }


def coder_agent(state: dict) -> dict:
    task_plan = state["task_plan"]
    user_prompt = state["user_prompt"]   # ✅ FIX 1
    step_idx = state.get("step_idx", 0)
    steps = task_plan.implementation_steps

    if step_idx >= len(steps):
        return state

    task = steps[step_idx]

    prompt = f"""
You are generating a WEB APPLICATION based on the user's request.

USER REQUEST:
{user_prompt}

FILE TO GENERATE:
{task.filepath}

MANDATORY RULES:
- The generated UI MUST directly satisfy the user request
- Do NOT generate a generic landing page unless explicitly requested
- If the app requires interaction, include JavaScript
- If the app requires layout or styling, include minimal CSS
- If generating index.html, include HTML + CSS + JS (inline is OK)
- Output ONLY valid code
- No markdown
- No explanations

Now generate the COMPLETE file content.
"""

    content = llm.invoke(prompt).content

    write_file.run({
        "path": task.filepath,
        "content": content
    })

    # ✅ FIX 2: pass user_prompt forward
    return {
        "task_plan": task_plan,
        "user_prompt": user_prompt,
        "step_idx": step_idx + 1
    }


graph = StateGraph(dict)

graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

graph.add_edge("planner", "architect")
graph.add_edge("architect", "coder")

graph.add_conditional_edges(
    "coder",
    lambda s: END
    if s["step_idx"] >= len(s["task_plan"].implementation_steps)
    else "coder",
    {"coder": "coder", END: END}
)


graph.set_entry_point("planner")
agent = graph.compile()




















