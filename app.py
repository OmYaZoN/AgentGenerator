import streamlit as st
from core.pipeline import run_pipeline

st.set_page_config(page_title="Agent Generator", layout="centered")

st.title("🧠 Agent Generator")
st.write("Describe your agent in 5–6 lines and get a deployable project ZIP.")

user_prompt = st.text_area(
    "Agent description",
    height=180,
    placeholder="Example: Create a research agent that reads articles and summarizes them."
)

if st.button("Generate Agent"):
    if not user_prompt.strip():
        st.warning("Please enter a description.")
    else:
        progress_bar = st.progress(0)
        status_text = st.empty()

        def progress_callback(progress, message):
            progress_bar.progress(progress)
            status_text.text(message)

        zip_path = run_pipeline(
            user_prompt,
            progress_callback=progress_callback
        )

        status_text.text("✅ Agent project ready!")

        with open(zip_path, "rb") as f:
            st.download_button(
                label="⬇ Download Agent Project",
                data=f,
                file_name="agent_project.zip",
                mime="application/zip"
            )
