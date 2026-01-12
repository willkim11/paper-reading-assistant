import streamlit as st
import asyncio
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from src.features.citation_graph import CitationGraphBuilder

st.set_page_config(page_title="Citations", page_icon="🔗")

st.title("🔗 Citation Graph")

if st.button("Build Graph"):
    builder = CitationGraphBuilder() # Needs API key in init really
    with st.spinner("Building citation graph..."):
        graph = asyncio.run(builder.build_graph("paper_id"))
        
        st.write(f"Nodes: {len(graph.nodes)}")
        st.write("Graph visualization placeholder")
