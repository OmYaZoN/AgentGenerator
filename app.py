import streamlit as st
from core.graph import build_graph

st.set_page_config(page_title="Agent Generator")

st.title("🧠 Agent Generator")

prompt = st.text_area(
    "Describe the agent you want",
    height=180,
    placeholder="A helpful research assistant that summarizes text"
)

if st.button("Generate Agent"):
    if not prompt.strip():
        st.warning("Please enter a description.")
    else:
        with st.spinner("Generating agent..."):
            graph = build_graph()
            result = graph.invoke({"user_prompt": prompt})

        st.success("Agent generated")

        st.download_button(
            "⬇ Download Agent Project",
            data=result["zip_bytes"],
            file_name="agent_project.zip",
            mime="application/zip",
        )
