import streamlit as st
import traceback
from agent.graph import agent

st.set_page_config(page_title="AI App Builder", layout="centered")

st.caption("This is a live agent-based system. Files are generated dynamically during execution.")

st.title("🚀 AI APP BUILDER")
st.write("Generate a project using AI agents.")

user_prompt = st.text_area(
    "Enter your project prompt",
    placeholder="e.g. Build a SaaS app using FastAPI and React",
    height=150
)

recursion_limit = st.slider(
    "Recursion Limit",
    min_value=10,
    max_value=300,
    value=100
)

if st.button("Generate Project"):
    if not user_prompt.strip():
        st.warning("Please enter a project prompt.")
        st.stop()

    with st.spinner("Running agent graph..."):
        try:
            result = agent.invoke(
                {"user_prompt": user_prompt},
                {"recursion_limit": recursion_limit}
            )

            st.success("Project generated successfully!")
            st.subheader("Final State")
            st.json(result)

        except Exception:
            st.error("Something went wrong while running the agent.")
            st.code(traceback.format_exc())

