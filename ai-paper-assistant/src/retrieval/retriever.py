from typing import List, Tuple, Optional, Any
from dataclasses import dataclass, field
import numpy as np
from rank_bm25 import BM25Okapi


@dataclass
class Chunk:
    """Retrieved Chunk"""
    content: str
    metadata: dict = field(default_factory=dict)
    score: float = 0.0
    source: str = ""  # "dense" or "sparse"


class HybridRetriever:
    """Keyword + Semantic Hybrid Search"""
    
    def __init__(
        self, 
        vector_store: Any,  # Chroma/Pinecone wrapper
        embedding_model: Any,
        reranker_model: Optional[Any] = None
    ):
        self.vector_store = vector_store
        self.embedding_model = embedding_model
        self.bm25_index = None
        self.reranker = reranker_model
        self.documents = []
        
    def build_bm25_index(self, documents: List[str]):
        """Builds BM25 index"""
        tokenized_docs = [doc.split() for doc in documents]
        self.bm25_index = BM25Okapi(tokenized_docs)
        self.documents = documents
        
    def retrieve(
        self, 
        query: str, 
        k: int = 10,
        dense_weight: float = 0.7
    ) -> List[Chunk]:
        """Performs hybrid search"""
        
        # 1. Dense retrieval
        dense_results = self._dense_search(query, k=k*2)
        
        # 2. Sparse retrieval (BM25)
        # Handle case where BM25 index is not built
        if self.bm25_index is None:
            return dense_results[:k]
            
        sparse_results = self._sparse_search(query, k=k*2)
        
        # 3. Reciprocal Rank Fusion
        fused_results = self._rrf_fusion(
            dense_results, 
            sparse_results,
            dense_weight=dense_weight
        )
        
        # 4. Reranking (Optional)
        if self.reranker:
            fused_results = self._rerank(query, fused_results)
        
        return fused_results[:k]
    
    def _dense_search(self, query: str, k: int) -> List[Chunk]:
        """Vector similarity search"""
        if not self.vector_store:
            return []
            
        query_embedding = self.embedding_model.encode(query)
        # Assumes vector_store returns (doc, score) tuples
        results = self.vector_store.similarity_search_with_score(
            query_embedding, k=k
        )
        return [
            Chunk(
                content=doc.page_content,
                metadata=doc.metadata,
                score=score,
                source="dense"
            )
            for doc, score in results
        ]
    
    def _sparse_search(self, query: str, k: int) -> List[Chunk]:
        """BM25 keyword search"""
        if not self.bm25_index:
            return []
            
        tokenized_query = query.split()
        scores = self.bm25_index.get_scores(tokenized_query)
        top_indices = np.argsort(scores)[::-1][:k]
        
        return [
            Chunk(
                content=self.documents[i],
                metadata={},
                score=scores[i],
                source="sparse"
            )
            for i in top_indices
        ]
    
    def _rrf_fusion(
        self, 
        dense: List[Chunk], 
        sparse: List[Chunk],
        dense_weight: float = 0.7,
        k: int = 60
    ) -> List[Chunk]:
        """Reciprocal Rank Fusion"""
        scores = {}
        
        for rank, chunk in enumerate(dense):
            key = chunk.content[:100]  # Simple hash by content
            scores[key] = scores.get(key, 0) + dense_weight / (k + rank + 1)
            
        for rank, chunk in enumerate(sparse):
            key = chunk.content[:100]
            scores[key] = scores.get(key, 0) + (1-dense_weight) / (k + rank + 1)
        
        # Combine lists to find objects (optimization needed map back to chunks)
        # Simplified: iterate dense + sparse, if key in scores, update score
        
        combined = dense + sparse
        unique_chunks_map = {}
        
        for chunk in combined:
            key = chunk.content[:100]
            if key not in unique_chunks_map:
                chunk.score = scores.get(key, 0)
                unique_chunks_map[key] = chunk
                
        sorted_chunks = sorted(
            unique_chunks_map.values(),
            key=lambda x: x.score,
            reverse=True
        )
                
        return sorted_chunks

    def _rerank(self, query: str, chunks: List[Chunk]) -> List[Chunk]:
        # Placeholder for reranking logic
        return chunks
