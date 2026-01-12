from dataclasses import dataclass, field
from typing import List, Dict, Optional
import pdfplumber
import re
from .latex_extractor import LatexExtractor
from .figure_extractor import FigureExtractor


@dataclass
class PaperSection:
    """论文 Section 数据类"""
    title: str
    content: str
    level: int  # 1: Major, 2: Minor
    page_start: int = 0
    page_end: int = 0


@dataclass
class Equation:
    """Equation data class"""
    latex: str
    context: str
    section: str = ""
    is_inline: bool = False


@dataclass
class PaperDocument:
    """Parsed Paper Document"""
    title: str
    authors: List[str]
    abstract: str
    sections: List[PaperSection]
    equations: List[Equation] = field(default_factory=list)
    figures: List[Dict] = field(default_factory=list)
    references: List[Dict] = field(default_factory=list)
    metadata: Dict = field(default_factory=dict)


class PaperParser:
    """Transfroms PDF into structured data"""
    
    def __init__(self):
        self.latex_extractor = LatexExtractor()
        self.figure_extractor = FigureExtractor()
        
    def parse(self, pdf_path: str) -> PaperDocument:
        """Parses PDF file and returns PaperDocument"""
        full_text = ""
        with pdfplumber.open(pdf_path) as pdf:
            full_text = self._extract_text(pdf)
            
        return PaperDocument(
            title=self._extract_title(full_text),
            authors=self._extract_authors(full_text),
            abstract=self._extract_abstract(full_text),
            sections=self._extract_sections(full_text),
            equations=self.latex_extractor.extract(full_text),
            figures=self.figure_extractor.extract(pdf_path),
            references=self._extract_references(full_text),
            metadata=self._extract_metadata(full_text)
        )
    
    def _extract_text(self, pdf) -> str:
        """Extracts text from PDF"""
        text = ""
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    
    def _extract_title(self, text: str) -> str:
        """Extracts title (Simple heuristic: first non-empty lines)"""
        lines = text.strip().split('\n')
        if lines:
            return lines[0].strip()
        return "Unknown Title"

    def _extract_authors(self, text: str) -> List[str]:
        """Extracts authors (Placeholder)"""
        # Complex to do with regex only, usually needs layout analysis
        return []

    def _extract_abstract(self, text: str) -> str:
        """Extracts abstract"""
        match = re.search(r'(?i)abstract[:\s]*(.*?)(?:\n\n|\n[A-Z])', text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return ""

    def _extract_sections(self, text: str) -> List[PaperSection]:
        """Splits text into sections"""
        # Very basic regex based section splitter for common paper formats (1. Introduction...)
        sections = []
        # Pattern for sections like "1. Introduction" or "I. Introduction"
        pattern = r'(?m)^(\d+\.|[IVX]+\.)\s+([A-Z].+)$'
        matches = list(re.finditer(pattern, text))
        
        if not matches:
             # Fallback: treat whole text as one section if no structure found
            return [PaperSection(title="Full Text", content=text, level=1)]

        for i, match in enumerate(matches):
            start = match.end()
            end = matches[i+1].start() if i + 1 < len(matches) else len(text)
            title = match.group(0).strip()
            content = text[start:end].strip()
            sections.append(PaperSection(
                title=title,
                content=content,
                level=1
            ))
            
        return sections

    def _extract_references(self, text: str) -> List[Dict]:
        return []

    def _extract_metadata(self, text: str) -> Dict:
        return {}
