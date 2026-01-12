from dataclasses import dataclass, field
from typing import List, Dict, Optional
import networkx as nx
import requests

@dataclass
class CitationNode:
    """Citation Node"""
    paper_id: str
    title: str
    authors: List[str]
    year: int
    citation_count: int
    importance_score: float


@dataclass
class CitationGraph:
    """Citation Graph"""
    graph: nx.DiGraph
    nodes: List[CitationNode]
    importance_scores: Dict[str, float]
    clusters: List[List[str]]


class CitationGraphBuilder:
    """Builds citation graph using Semantic Scholar API"""
    
    SEMANTIC_SCHOLAR_API = "https://api.semanticscholar.org/graph/v1"
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.headers = {"x-api-key": api_key} if api_key else {}
        
    async def build_graph(
        self, 
        paper_id: str,
        depth: int = 2,
        max_citations: int = 50
    ) -> CitationGraph:
        """Builds graph"""
        
        graph = nx.DiGraph()
        
        # 1. Fetch center paper
        try:
            center_paper = await self._fetch_paper(paper_id)
            if not center_paper:
                 return self._empty_graph()

            graph.add_node(
                paper_id,
                **self._paper_to_node_attrs(center_paper)
            )
            
            # 2. Add References (Simple implementation for now)
            # In a real async environment, we need to handle these efficiently
            
            # 3. Add Citations
            
            # 4. Importance (PageRank)
            importance = nx.pagerank(graph) if len(graph) > 0 else {}
            
            # 5. Clusters
            clusters = []

            return CitationGraph(
                graph=graph,
                nodes=self._extract_nodes(graph),
                importance_scores=importance,
                clusters=clusters
            )
        except Exception as e:
            print(f"Error building graph: {e}")
            return self._empty_graph()

    async def _fetch_paper(self, paper_id: str) -> dict:
        # Placeholder for actual API call to avoid dependency on valid API key for now
        return {
            "title": "Sample Paper",
            "authors": [{"name": "Author 1"}],
            "year": 2024,
            "citationCount": 10,
            "abstract": "Abstract..."
        }
    
    def _paper_to_node_attrs(self, paper: dict) -> dict:
        return {
            "title": paper.get("title", ""),
            "authors": [a["name"] for a in paper.get("authors", [])],
            "year": paper.get("year", 0),
            "citation_count": paper.get("citationCount", 0)
        }

    def _extract_nodes(self, graph: nx.DiGraph) -> List[CitationNode]:
        nodes = []
        for node_id, attrs in graph.nodes(data=True):
            nodes.append(CitationNode(
                paper_id=node_id,
                title=attrs.get("title", ""),
                authors=attrs.get("authors", []),
                year=attrs.get("year", 0),
                citation_count=attrs.get("citation_count", 0),
                importance_score=0.1
            ))
        return nodes

    def _empty_graph(self):
        return CitationGraph(nx.DiGraph(), [], {}, [])
