from dataclasses import dataclass
from typing import List, Optional, Dict
from ..ingestion.pdf_parser import PaperDocument, Equation
import asyncio

@dataclass
class QuickSummary:
    """5-Minute Summary Result"""
    one_liner: str
    key_contributions: List[str]
    method_overview: str
    key_equations: List[dict]
    result_highlights: str
    limitations: str
    total_reading_time: str = "5 min"


class QuickUnderstandGenerator:
    """Generates 5-minute summary"""
    
    def __init__(self, llm_client, prompt_manager):
        self.llm = llm_client
        self.prompts = prompt_manager
        
    async def generate(self, paper: PaperDocument) -> QuickSummary:
        """Generates summary"""
        
        # In parallel generation for better performance
        results = await asyncio.gather(
            self._generate_one_liner(paper),
            self._extract_contributions(paper),
            self._explain_method(paper),
            self._explain_equations(paper.equations[:3]),
            self._summarize_results(paper),
            self._extract_limitations(paper)
        )
        
        return QuickSummary(
            one_liner=results[0],
            key_contributions=results[1],
            method_overview=results[2],
            key_equations=results[3],
            result_highlights=results[4],
            limitations=results[5]
        )
    
    async def _generate_one_liner(self, paper: PaperDocument) -> str:
        prompt = self.prompts.build_one_liner_prompt(
            title=paper.title,
            abstract=paper.abstract
        )
        return await self.llm.generate(prompt, max_tokens=100)
    
    async def _extract_contributions(self, paper: PaperDocument) -> List[str]:
        # Helper to get introduction if exists
        intro = ""
        for sec in paper.sections:
            if "introduction" in sec.title.lower():
                intro = sec.content[:1000] # truncate
                break
        
        prompt = self.prompts.build_contributions_prompt(
            abstract=paper.abstract,
            introduction=intro
        )
        response = await self.llm.generate(prompt, max_tokens=500)
        return [line.strip("- ") for line in response.split("\n") if line.strip("- ")]
    
    async def _explain_method(self, paper: PaperDocument) -> str:
        # Placeholder
        return "The method uses a transformer-based architecture..."

    async def _explain_equations(self, equations: List[Equation]) -> List[dict]:
        explained = []
        for eq in equations:
            prompt = self.prompts.build_equation_prompt(
                latex=eq.latex,
                context=eq.context
            )
            explanation = await self.llm.generate(prompt, max_tokens=300)
            explained.append({
                "latex": eq.latex,
                "explanation": explanation
            })
        return explained

    async def _summarize_results(self, paper: PaperDocument) -> str:
        return "Achieved SOTA on 3 benchmarks."

    async def _extract_limitations(self, paper: PaperDocument) -> str:
        return "High computational cost."
