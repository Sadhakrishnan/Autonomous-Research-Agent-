import streamlit as st
import requests
import json

st.set_page_config(page_title="Autonomous Research Agent", layout="wide")

st.title("🧠 Autonomous Research Agent")
st.markdown("Generate comprehensive research reports with multi-agent orchestration and RAG.")

with st.sidebar:
    st.header("Settings")
    api_url = st.text_input("API URL", value="http://localhost:8000")
    iterations = st.slider("Refinement Iterations", min_value=0, max_value=3, value=1)
    
topic = st.text_input("Research Topic", placeholder="e.g., The future of quantum computing in cryptography")

if st.button("Start Research"):
    if not topic:
        st.error("Please enter a topic.")
    else:
        with st.spinner("Researching... This may take a few minutes as agents are working."):
            try:
                response = requests.post(
                    f"{api_url}/research",
                    json={"topic": topic, "iterations": iterations},
                    timeout=600  # Long timeout for research
                )
                
                if response.status_code == 200:
                    data = response.json()
                    report = data["report"]
                    
                    st.success("Research Complete!")
                    st.markdown("---")
                    st.markdown(report)
                    
                    st.download_button(
                        label="Download Report as Markdown",
                        data=report,
                        file_name=f"research_report_{topic.replace(' ', '_')}.md",
                        mime="text/markdown"
                    )
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")
            except Exception as e:
                st.error(f"Connection failed: {str(e)}")

st.markdown("---")
st.caption("Powered by LangChain, OpenAI, and FastAPI")
