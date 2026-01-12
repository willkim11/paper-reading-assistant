import streamlit as st
import os

st.set_page_config(
    page_title="AI Paper Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Research Paper Assistant")

st.markdown("""
Welcome to the AI Research Paper Assistant!

### Features
- **📄 Upload**: Upload your PDF papers.
- **📊 Analysis**: Get a 5-minute summary and deep dive.
- **💬 Q&A**: Chat with your papers.
- **🔗 Citations**: Explore citation networks.

### Getting Started
1. Go to the **Upload** page to add a paper.
2. Visit **Analysis** to see the summary.
3. Use **Q&A** to ask questions.
""")

# Sidebar
with st.sidebar:
    st.info("Paper Reading Assistant v0.1")
    if os.path.exists(".env"):
        st.success("Environment loaded")
    else:
        st.warning(".env file not found")
