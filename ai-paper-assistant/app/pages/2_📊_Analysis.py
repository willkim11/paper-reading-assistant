import streamlit as st
import asyncio
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from src.features.quick_understand import QuickUnderstandGenerator
from src.generation.llm_client import OpenAIClient
from src.generation.prompt_templates import PromptManager

st.set_page_config(page_title="Analysis", page_icon="📊")

st.title("📊 Paper Analysis")

if 'current_paper' not in st.session_state:
    st.warning("Please upload and parse a paper first.")
else:
    paper = st.session_state['current_paper']
    st.header(paper.title)
    
    if st.button("Generate 5-Minute Summary"):
        llm = OpenAIClient() # Mock client
        prompts = PromptManager()
        generator = QuickUnderstandGenerator(llm, prompts)
        
        with st.spinner("Generating summary..."):
            # run async function in sync streamlit
            summary = asyncio.run(generator.generate(paper))
            
            st.subheader("One Liner")
            st.info(summary.one_liner)
            
            st.subheader("Key Contributions")
            for item in summary.key_contributions:
                st.write(f"- {item}")
                
            st.subheader("Method Overview")
            st.write(summary.method_overview)
