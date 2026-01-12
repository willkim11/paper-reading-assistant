import sys
import os
import importlib

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

modules_to_check = [
    "src.ingestion.pdf_parser",
    "src.ingestion.latex_extractor",
    "src.ingestion.figure_extractor",
    "src.retrieval.retriever",
    "src.generation.llm_client",
    "src.generation.prompt_templates",
    "src.generation.qa_engine",
    "src.features.quick_understand",
    "src.features.citation_graph",
    "app.streamlit_app"
]

print("Verifying module imports...")
failed = []
for module in modules_to_check:
    try:
        importlib.import_module(module)
        print(f"✅ {module} imported successfully")
    except Exception as e:
        print(f"❌ {module} failed to import: {e}")
        failed.append(module)

if failed:
    print(f"\nFailed modules: {failed}")
    sys.exit(1)
else:
    print("\nAll modules verified successfully!")
    sys.exit(0)
