import streamlit as st
import asyncio
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from src.generation.qa_engine import PaperQAEngine
from src.generation.llm_client import OpenAIClient
from src.generation.prompt_templates import PromptManager
from src.retrieval.retriever import HybridRetriever

st.set_page_config(page_title="Q&A", page_icon="💬")

st.title("💬 Q&A with Paper")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about the paper"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Mocking components
        llm = OpenAIClient()
        # Mock retriever
        retriever = HybridRetriever(None, None) 
        prompts = PromptManager()
        engine = PaperQAEngine(llm, retriever, prompts)
        
        response = asyncio.run(engine.answer(prompt, "paper_id"))
        
        st.markdown(response.answer)
        st.session_state.messages.append({"role": "assistant", "content": response.answer})
