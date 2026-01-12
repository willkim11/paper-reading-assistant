import streamlit as st
import os
import shutil
from pathlib import Path

# Fix import path to include src
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from src.ingestion.pdf_parser import PaperParser

st.set_page_config(page_title="Upload Paper", page_icon="📄")

st.title("📄 Upload Research Paper")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    # Save file
    save_dir = Path("data/raw")
    save_dir.mkdir(parents=True, exist_ok=True)
    
    save_path = save_dir / uploaded_file.name
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.success(f"File saved to {save_path}")
    
    # Trigger parsing
    if st.button("Parse Paper"):
        with st.spinner("Parsing PDF..."):
            try:
                parser = PaperParser()
                # We need to handle async if parser becomes async, currently sync
                doc = parser.parse(str(save_path))
                
                st.session_state['current_paper'] = doc
                st.success(f"Successfully parsed: {doc.title}")
                st.json({
                    "Title": doc.title,
                    "Sections": len(doc.sections),
                    "Equations": len(doc.equations)
                })
            except Exception as e:
                st.error(f"Error parsing file: {e}")
