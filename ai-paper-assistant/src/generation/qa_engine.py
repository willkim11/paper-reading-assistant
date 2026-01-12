from typing import List, Optional
from dataclasses import dataclass
from .llm_client import LLMClient
from .prompt_templates import PromptManager
from ..retrieval.retriever import HybridRetriever, Chunk


@dataclass
class Answer:
    """QA Response"""
    answer: str
    confidence: float
    sources: List[Chunk]
    follow_up_questions: List[str]


class PaperQAEngine:
    """Paper QA Engine"""
    
    def __init__(
        self, 
        llm_client: LLMClient,
        retriever: HybridRetriever,
        prompt_manager: PromptManager
    ):
        self.llm = llm_client
        self.retriever = retriever
        self.prompts = prompt_manager
        
    async def answer(
        self, 
        question: str, 
        paper_id: str, # Not used in this simplified version, assuming retriever has the doc
        mode: str = "detailed",  # quick | detailed | expert
        chat_history: Optional[List] = None
    ) -> Answer:
        """Generates answer for a question."""
        
        # 1. Retrieve relevant chunks
        context_chunks = self.retriever.retrieve(
            query=question,
            k=self._get_k_for_mode(mode)
        )
        
        # 2. Format context
        context = self._format_context(context_chunks)
        
        # 3. Build prompt
        prompt = self.prompts.build_qa_prompt(
            question=question,
            context=context,
            mode=mode,
            chat_history=chat_history
        )
        
        # 4. Generate LLM response
        response = await self.llm.generate(
            prompt=prompt,
            max_tokens=self._get_max_tokens(mode),
            temperature=0.3
        )
        
        # 5. Post-process
        return self._postprocess(response, context_chunks)
    
    def _get_k_for_mode(self, mode: str) -> int:
        return {"quick": 3, "detailed": 7, "expert": 10}.get(mode, 5)
    
    def _get_max_tokens(self, mode: str) -> int:
        return {"quick": 300, "detailed": 800, "expert": 1500}.get(mode, 500)
    
    def _format_context(self, chunks: List[Chunk]) -> str:
        context_parts = []
        for i, chunk in enumerate(chunks, 1):
            context_parts.append(f"[Source {i}]\n{chunk.content}\n")
        return "\n".join(context_parts)
    
    def _postprocess(
        self, 
        response: str, 
        sources: List[Chunk]
    ) -> Answer:
        """Post-process response."""
        return Answer(
            answer=response,
            confidence=self._calculate_confidence(response, sources),
            sources=sources,
            follow_up_questions=self._generate_follow_ups(response)
        )

    def _calculate_confidence(self, response: str, sources: List[Chunk]) -> float:
        # Placeholder confidence scoring
        return 0.85

    def _generate_follow_ups(self, response: str) -> List[str]:
        # Placeholder follow-ups
        return ["What is the methodology?", "How was the evaluation done?"]
