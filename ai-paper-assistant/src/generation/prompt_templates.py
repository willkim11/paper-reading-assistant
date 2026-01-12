from typing import List, Optional

class PromptManager:
    """Manages prompt templates."""
    
    def build_qa_prompt(
        self, 
        question: str, 
        context: str, 
        mode: str = "detailed",
        chat_history: Optional[List] = None
    ) -> str:
        """Constructs prompt for QA."""
        base_prompt = f"""You are an AI research assistant. Answer the question based on the provided context.
If the answer is not in the context, say "I cannot find the answer in the paper."

Context:
{context}

Question: {question}

Answer:"""
        return base_prompt

    def build_one_liner_prompt(self, title: str, abstract: str) -> str:
        return f"Summarize the paper '{title}' in one sentence based on this abstract:\n{abstract}"

    def build_contributions_prompt(self, abstract: str, introduction: str) -> str:
        return f"List 3 key contributions of this paper based on the abstract and intro:\nAbstract: {abstract}\nIntro: {introduction}"

    def build_equation_prompt(self, latex: str, context: str) -> str:
        return f"Explain this equation: {latex}\nContext: {context}"
