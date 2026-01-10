import streamlit as st
import traceback
import os
import streamlit.components.v1 as components
from agent.graph import agent

st.set_page_config(page_title="AI App Builder", layout="centered")

st.caption("This is a live agent-based system. Files are generated dynamically during execution.")

st.title("🚀 AI APP BUILDER")
st.write("Generate a project using AI agents.")

user_prompt = st.text_area(
    "Enter your project prompt",
    placeholder="e.g. Build a simple calculator web app",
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
            safe_limit = min(recursion_limit, 20)

            result = agent.invoke(
                {"user_prompt": user_prompt},
                {"recursion_limit": safe_limit}
            )

           
            st.success("Project generated successfully!")
            st.subheader("Final State")
            st.json(result)

            # ---- LIVE UI PREVIEW ----
            if os.path.exists("index.html"):
                st.subheader("🖥️ Live App Preview")

                with open("index.html", "r", encoding="utf-8") as f:
                    html_code = f.read()

                components.html(
                    html_code,
                    height=500,
                    scrolling=True
                )
            else:
                st.info("No UI files found. The project may not be a web app.")

        except Exception:
            st.error("Something went wrong while running the agent.")
            st.code(traceback.format_exc())

