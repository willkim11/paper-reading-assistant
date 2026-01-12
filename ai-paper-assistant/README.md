# AI Paper Reading Assistant

An AI-powered assistant for reading and understanding arXiv research papers.

## Features

- **PDF Parsing**: Extracts text, equations, and figures from PDFs.
- **5-Minute Summary**: Quickly understand the core contributions, key equations, and results of a paper.
- **Interactive Q&A**: Ask questions about the paper and get answers with citations.
- **Citation Graph**: Visualize the paper's citation network.
- **Latex Support**: Detailed explanation of mathematical equations.

## Setup

1. Clone the repository.
   ```bash
   git clone <repository_url>
   cd ai-paper-assistant
   ```

2. Create a virtual environment and install dependencies.
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Configure environment variables.
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. Run the application.
   ```bash
   streamlit run app/streamlit_app.py
   ```

## Directory Structure
See [Architecture Document](./docs/ARCHITECTURE.md) for details.
