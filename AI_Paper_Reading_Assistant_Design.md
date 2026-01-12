# AI 논문 리딩 어시스턴트 - 프로젝트 설계 문서

## 목차

1. [프로젝트 개요](#1-프로젝트-개요)
2. [디렉토리 구조](#2-디렉토리-구조)
3. [파인튜닝 전략](#3-파인튜닝-전략)
4. [핵심 모듈 설계](#4-핵심-모듈-설계)
5. [차별화 기능](#5-차별화-기능)
6. [평가 지표](#6-평가-지표)
7. [개발 로드맵](#7-개발-로드맵)
8. [기술 스택](#8-기술-스택)

---

## 1. 프로젝트 개요

### 1.1 서비스 컨셉

arXiv 논문을 업로드하면 핵심 내용 요약, 주요 수식 설명, 관련 논문 추천을 제공하는 AI 어시스턴트

### 1.2 타겟 유저

- 대학생 (학부/대학원)
- AI/ML 연구자
- 기업 R&D 엔지니어

### 1.3 핵심 기술

| 기술 영역 | 사용 기술 |
|----------|----------|
| PDF 파싱 | PyPDF2, pdfplumber, nougat |
| 질의응답 | RAG (Retrieval-Augmented Generation) |
| LLM | GPT-4 API, Claude API, 파인튜닝 모델 |
| 웹 UI | Streamlit / Gradio |
| 벡터 DB | Pinecone / Chroma |

### 1.4 차별화 포인트

- 수식을 LaTeX로 추출하여 상세 설명
- 논문 간 인용 관계 시각화
- "이 논문을 5분 안에 이해하기" 기능
- 파인튜닝을 통한 논문 특화 성능

### 1.5 수익 모델

| 티어 | 가격 | 기능 |
|-----|------|------|
| Free | 무료 | 월 5편 분석, 기본 요약 |
| Pro | $9.99/월 | 월 30편 분석, 전체 기능 |
| Team | $29.99/월 | 무제한, API 접근, 팀 협업 |

---

## 2. 디렉토리 구조

```
ai-paper-assistant/
│
├── 📁 docs/                          # 프로젝트 문서
│   ├── README.md
│   ├── ARCHITECTURE.md
│   ├── API_DOCS.md
│   └── DEPLOYMENT.md
│
├── 📁 data/                          # 데이터 관련
│   ├── 📁 raw/                       # 원본 PDF 저장
│   ├── 📁 processed/                 # 파싱된 데이터
│   ├── 📁 embeddings/                # 벡터 임베딩 캐시
│   └── 📁 fine_tuning/               # 파인튜닝 데이터셋
│       ├── train.jsonl
│       ├── valid.jsonl
│       └── test.jsonl
│
├── 📁 src/                           # 핵심 소스 코드
│   ├── 📁 ingestion/                 # PDF 파싱 모듈
│   │   ├── __init__.py
│   │   ├── pdf_parser.py             # PDF 텍스트 추출
│   │   ├── latex_extractor.py        # 수식 추출
│   │   ├── figure_extractor.py       # 이미지/테이블 추출
│   │   └── metadata_parser.py        # 논문 메타데이터
│   │
│   ├── 📁 processing/                # 텍스트 처리
│   │   ├── __init__.py
│   │   ├── chunker.py                # 청킹 전략
│   │   ├── preprocessor.py           # 전처리
│   │   └── section_classifier.py     # 섹션 분류
│   │
│   ├── 📁 embedding/                 # 임베딩 모듈
│   │   ├── __init__.py
│   │   ├── embedder.py               # 임베딩 생성
│   │   └── vector_store.py           # 벡터 DB 연동
│   │
│   ├── 📁 retrieval/                 # RAG 검색
│   │   ├── __init__.py
│   │   ├── retriever.py              # 검색 로직
│   │   ├── reranker.py               # 재순위화
│   │   └── hybrid_search.py          # 하이브리드 검색
│   │
│   ├── 📁 generation/                # LLM 생성
│   │   ├── __init__.py
│   │   ├── llm_client.py             # API 클라이언트
│   │   ├── prompt_templates.py       # 프롬프트 템플릿
│   │   ├── summarizer.py             # 요약 생성
│   │   ├── qa_engine.py              # Q&A 엔진
│   │   └── latex_explainer.py        # 수식 설명
│   │
│   ├── 📁 fine_tuning/               # 파인튜닝 모듈
│   │   ├── __init__.py
│   │   ├── data_collector.py         # 학습 데이터 수집
│   │   ├── data_formatter.py         # 데이터 포맷팅
│   │   ├── trainer.py                # 학습 스크립트
│   │   ├── evaluator.py              # 성능 평가
│   │   └── configs/
│   │       ├── lora_config.yaml
│   │       └── qlora_config.yaml
│   │
│   ├── 📁 features/                  # 핵심 기능
│   │   ├── __init__.py
│   │   ├── quick_understand.py       # 5분 이해하기
│   │   ├── citation_graph.py         # 인용 관계 분석
│   │   └── paper_recommender.py      # 관련 논문 추천
│   │
│   └── 📁 utils/                     # 유틸리티
│       ├── __init__.py
│       ├── config.py                 # 설정 관리
│       ├── logger.py                 # 로깅
│       └── cache.py                  # 캐싱
│
├── 📁 api/                           # API 서버
│   ├── __init__.py
│   ├── main.py                       # FastAPI 엔드포인트
│   ├── routes/
│   │   ├── upload.py
│   │   ├── analysis.py
│   │   ├── qa.py
│   │   └── subscription.py
│   ├── models/                       # Pydantic 모델
│   │   ├── request.py
│   │   └── response.py
│   └── middleware/
│       ├── auth.py                   # 인증
│       └── rate_limiter.py           # 사용량 제한
│
├── 📁 app/                           # 프론트엔드 UI
│   ├── streamlit_app.py              # Streamlit 메인
│   ├── pages/
│   │   ├── 1_📄_Upload.py
│   │   ├── 2_📊_Analysis.py
│   │   ├── 3_💬_QA.py
│   │   ├── 4_🔗_Citations.py
│   │   └── 5_⚙️_Settings.py
│   ├── components/
│   │   ├── pdf_viewer.py
│   │   ├── latex_renderer.py
│   │   └── graph_visualizer.py
│   └── assets/
│       └── styles.css
│
├── 📁 tests/                         # 테스트
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── 📁 scripts/                       # 실행 스크립트
│   ├── setup_vectordb.py
│   ├── collect_training_data.py
│   ├── run_fine_tuning.py
│   └── evaluate_model.py
│
├── 📁 notebooks/                     # 실험 노트북
│   ├── 01_pdf_parsing_experiments.ipynb
│   ├── 02_embedding_comparison.ipynb
│   ├── 03_rag_optimization.ipynb
│   ├── 04_fine_tuning_experiments.ipynb
│   └── 05_evaluation_analysis.ipynb
│
├── 📁 configs/                       # 설정 파일
│   ├── config.yaml
│   ├── prompts.yaml
│   └── logging.yaml
│
├── 📁 deployment/                    # 배포 관련
│   ├── Dockerfile
│   ├── docker-compose.yaml
│   ├── kubernetes/
│   └── terraform/
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── Makefile
```

---

## 3. 파인튜닝 전략

### 3.1 목표

기존 LLM 대비 논문 이해 및 설명 성능을 향상시키기 위한 도메인 특화 파인튜닝

### 3.2 데이터 수집 파이프라인

```
📁 src/fine_tuning/
│
├── data_collector.py
│   ├── ArxivCrawler              # arXiv 논문 수집
│   ├── PaperQACollector          # 논문 Q&A 데이터 생성
│   └── SummaryCollector          # 요약 데이터 생성
│
├── data_formatter.py
│   ├── InstructionFormatter      # Instruction 형식 변환
│   ├── ConversationFormatter     # 대화 형식 변환
│   └── QAFormatter               # Q&A 형식 변환
```

### 3.3 학습 데이터 구조

**요약 태스크**
```json
{
  "instruction": "다음 논문의 핵심 기여점을 3가지로 요약해주세요.",
  "input": "[논문 Abstract 및 Introduction 텍스트]",
  "output": "1. **[첫 번째 기여점]**: ...\n2. **[두 번째 기여점]**: ...\n3. **[세 번째 기여점]**: ..."
}
```

**수식 설명 태스크**
```json
{
  "instruction": "다음 수식의 의미와 각 변수를 설명해주세요.",
  "input": "$\\mathcal{L} = -\\sum_{i} y_i \\log(\\hat{y}_i)$",
  "output": "이 수식은 **Cross-Entropy Loss**입니다.\n- $\\mathcal{L}$: 손실 함수 값\n- $y_i$: 실제 레이블 (one-hot)\n- $\\hat{y}_i$: 모델의 예측 확률\n..."
}
```

**Q&A 태스크**
```json
{
  "instruction": "논문의 실험 결과에 대해 질문에 답변해주세요.",
  "input": "Context: [논문 실험 섹션]\nQuestion: 베이스라인 대비 성능 향상은 얼마인가요?",
  "output": "본 논문에서 제안한 방법은 베이스라인 대비 **BLEU 점수 3.2점**, **ROUGE-L 2.8점** 향상되었습니다. 특히..."
}
```

### 3.4 파인튜닝 설정

```yaml
# configs/qlora_config.yaml
model:
  base_model: "meta-llama/Llama-3.1-8B-Instruct"
  quantization: "4bit"  # QLoRA 사용

lora:
  r: 16                              # LoRA rank
  lora_alpha: 32                     # LoRA alpha
  target_modules:                    # 타겟 모듈
    - "q_proj"
    - "v_proj"
    - "k_proj"
    - "o_proj"
    - "gate_proj"
    - "up_proj"
    - "down_proj"
  lora_dropout: 0.05

training:
  num_epochs: 3
  batch_size: 4
  gradient_accumulation_steps: 4
  learning_rate: 2e-4
  lr_scheduler_type: "cosine"
  warmup_ratio: 0.03
  max_seq_length: 4096
  fp16: true

data:
  train_path: "data/fine_tuning/train.jsonl"
  valid_path: "data/fine_tuning/valid.jsonl"
  test_path: "data/fine_tuning/test.jsonl"
  
evaluation:
  eval_steps: 100
  save_steps: 500
  metrics: 
    - "rouge"
    - "bleu"
    - "bertscore"
```

### 3.5 데이터셋 규모 목표

| 태스크 | 학습 데이터 | 검증 데이터 | 테스트 데이터 |
|--------|-----------|-----------|-------------|
| 논문 요약 | 10,000 | 1,000 | 1,000 |
| 수식 설명 | 5,000 | 500 | 500 |
| Q&A | 15,000 | 1,500 | 1,500 |
| 총계 | 30,000 | 3,000 | 3,000 |

---

## 4. 핵심 모듈 설계

### 4.1 PDF 파싱 모듈

```python
# src/ingestion/pdf_parser.py
from dataclasses import dataclass
from typing import List, Dict, Optional
import pdfplumber
from .latex_extractor import LatexExtractor
from .figure_extractor import FigureExtractor


@dataclass
class PaperSection:
    """논문 섹션 데이터 클래스"""
    title: str
    content: str
    level: int  # 1: 대제목, 2: 소제목, etc.
    page_start: int
    page_end: int


@dataclass
class Equation:
    """수식 데이터 클래스"""
    latex: str
    context: str  # 수식 주변 텍스트
    section: str
    is_inline: bool


@dataclass
class PaperDocument:
    """파싱된 논문 문서"""
    title: str
    authors: List[str]
    abstract: str
    sections: List[PaperSection]
    equations: List[Equation]
    figures: List[Dict]
    references: List[Dict]
    metadata: Dict


class PaperParser:
    """논문 PDF를 구조화된 데이터로 변환"""
    
    def __init__(self):
        self.text_extractor = pdfplumber
        self.latex_extractor = LatexExtractor()
        self.figure_extractor = FigureExtractor()
        
    def parse(self, pdf_path: str) -> PaperDocument:
        """PDF 파일을 파싱하여 PaperDocument 반환"""
        with pdfplumber.open(pdf_path) as pdf:
            raw_text = self._extract_text(pdf)
            
        return PaperDocument(
            title=self._extract_title(raw_text),
            authors=self._extract_authors(raw_text),
            abstract=self._extract_abstract(raw_text),
            sections=self._extract_sections(raw_text),
            equations=self.latex_extractor.extract(raw_text),
            figures=self.figure_extractor.extract(pdf_path),
            references=self._extract_references(raw_text),
            metadata=self._extract_metadata(raw_text)
        )
    
    def _extract_text(self, pdf) -> str:
        """PDF에서 텍스트 추출"""
        text = ""
        for page in pdf.pages:
            text += page.extract_text() or ""
        return text
    
    def _extract_sections(self, text: str) -> List[PaperSection]:
        """섹션별로 텍스트 분리"""
        # 구현 로직
        pass
```

### 4.2 RAG 검색 모듈

```python
# src/retrieval/retriever.py
from typing import List, Tuple
from dataclasses import dataclass
import numpy as np
from rank_bm25 import BM25Okapi


@dataclass
class Chunk:
    """검색된 청크"""
    content: str
    metadata: dict
    score: float
    source: str  # "dense" or "sparse"


class HybridRetriever:
    """키워드 + 시맨틱 하이브리드 검색"""
    
    def __init__(
        self, 
        vector_store,  # Chroma/Pinecone
        embedding_model,
        reranker_model=None
    ):
        self.vector_store = vector_store
        self.embedding_model = embedding_model
        self.bm25_index = None
        self.reranker = reranker_model
        
    def build_bm25_index(self, documents: List[str]):
        """BM25 인덱스 구축"""
        tokenized_docs = [doc.split() for doc in documents]
        self.bm25_index = BM25Okapi(tokenized_docs)
        self.documents = documents
        
    def retrieve(
        self, 
        query: str, 
        k: int = 10,
        dense_weight: float = 0.7
    ) -> List[Chunk]:
        """하이브리드 검색 수행"""
        
        # 1. Dense retrieval (벡터 검색)
        dense_results = self._dense_search(query, k=k*2)
        
        # 2. Sparse retrieval (BM25)
        sparse_results = self._sparse_search(query, k=k*2)
        
        # 3. Reciprocal Rank Fusion
        fused_results = self._rrf_fusion(
            dense_results, 
            sparse_results,
            dense_weight=dense_weight
        )
        
        # 4. Reranking (선택적)
        if self.reranker:
            fused_results = self._rerank(query, fused_results)
        
        return fused_results[:k]
    
    def _dense_search(self, query: str, k: int) -> List[Chunk]:
        """벡터 유사도 검색"""
        query_embedding = self.embedding_model.encode(query)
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
        """BM25 키워드 검색"""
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
            key = chunk.content[:100]  # 청크 식별자
            scores[key] = scores.get(key, 0) + dense_weight / (k + rank + 1)
            
        for rank, chunk in enumerate(sparse):
            key = chunk.content[:100]
            scores[key] = scores.get(key, 0) + (1-dense_weight) / (k + rank + 1)
        
        # 점수순 정렬
        sorted_chunks = sorted(
            dense + sparse,
            key=lambda x: scores.get(x.content[:100], 0),
            reverse=True
        )
        
        # 중복 제거
        seen = set()
        unique_chunks = []
        for chunk in sorted_chunks:
            key = chunk.content[:100]
            if key not in seen:
                seen.add(key)
                chunk.score = scores[key]
                unique_chunks.append(chunk)
                
        return unique_chunks
```

### 4.3 Q&A 엔진

```python
# src/generation/qa_engine.py
from typing import List, Optional
from dataclasses import dataclass
from .llm_client import LLMClient
from .prompt_templates import PromptManager
from ..retrieval.retriever import HybridRetriever, Chunk


@dataclass
class Answer:
    """Q&A 응답"""
    answer: str
    confidence: float
    sources: List[Chunk]
    follow_up_questions: List[str]


class PaperQAEngine:
    """논문 특화 Q&A 엔진"""
    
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
        paper_id: str,
        mode: str = "detailed",  # quick | detailed | expert
        chat_history: Optional[List] = None
    ) -> Answer:
        """질문에 대한 답변 생성"""
        
        # 1. 관련 청크 검색
        context_chunks = self.retriever.retrieve(
            query=question,
            k=self._get_k_for_mode(mode)
        )
        
        # 2. 컨텍스트 구성
        context = self._format_context(context_chunks)
        
        # 3. 프롬프트 구성
        prompt = self.prompts.build_qa_prompt(
            question=question,
            context=context,
            mode=mode,
            chat_history=chat_history
        )
        
        # 4. LLM 생성
        response = await self.llm.generate(
            prompt=prompt,
            max_tokens=self._get_max_tokens(mode),
            temperature=0.3
        )
        
        # 5. 응답 후처리
        return self._postprocess(response, context_chunks)
    
    def _get_k_for_mode(self, mode: str) -> int:
        """모드별 검색 청크 수"""
        return {"quick": 3, "detailed": 7, "expert": 10}.get(mode, 5)
    
    def _get_max_tokens(self, mode: str) -> int:
        """모드별 최대 토큰 수"""
        return {"quick": 300, "detailed": 800, "expert": 1500}.get(mode, 500)
    
    def _format_context(self, chunks: List[Chunk]) -> str:
        """청크들을 컨텍스트 문자열로 변환"""
        context_parts = []
        for i, chunk in enumerate(chunks, 1):
            context_parts.append(f"[Source {i}]\n{chunk.content}\n")
        return "\n".join(context_parts)
    
    def _postprocess(
        self, 
        response: str, 
        sources: List[Chunk]
    ) -> Answer:
        """응답 후처리"""
        return Answer(
            answer=response,
            confidence=self._calculate_confidence(response, sources),
            sources=sources,
            follow_up_questions=self._generate_follow_ups(response)
        )
```

---

## 5. 차별화 기능

### 5.1 "5분 안에 이해하기" 기능

```python
# src/features/quick_understand.py
from dataclasses import dataclass
from typing import List
from ..ingestion.pdf_parser import PaperDocument, Equation


@dataclass
class QuickSummary:
    """5분 요약 결과"""
    one_liner: str                    # 한 줄 요약 (30초)
    key_contributions: List[str]      # 핵심 기여점 3가지 (1분)
    method_overview: str              # 방법론 핵심 (1.5분)
    key_equations: List[dict]         # 주요 수식 설명 (1분)
    result_highlights: str            # 실험 결과 하이라이트 (1분)
    limitations: str                  # 한계점 및 향후 연구 (30초)
    total_reading_time: str = "5분"


class QuickUnderstandGenerator:
    """논문 핵심 요약 생성 (5분 분량)"""
    
    def __init__(self, llm_client, prompt_manager):
        self.llm = llm_client
        self.prompts = prompt_manager
        
    async def generate(self, paper: PaperDocument) -> QuickSummary:
        """5분 요약 생성"""
        
        return QuickSummary(
            # 1. 한 줄 요약 (30초)
            one_liner=await self._generate_one_liner(paper),
            
            # 2. 핵심 기여점 3가지 (1분)
            key_contributions=await self._extract_contributions(paper),
            
            # 3. 방법론 핵심 다이어그램 설명 (1.5분)
            method_overview=await self._explain_method(paper),
            
            # 4. 주요 수식 설명 (1분)
            key_equations=await self._explain_equations(
                paper.equations[:3]
            ),
            
            # 5. 실험 결과 하이라이트 (1분)
            result_highlights=await self._summarize_results(paper),
            
            # 6. 한계점 및 향후 연구 (30초)
            limitations=await self._extract_limitations(paper)
        )
    
    async def _generate_one_liner(self, paper: PaperDocument) -> str:
        """한 줄 요약 생성"""
        prompt = self.prompts.build_one_liner_prompt(
            title=paper.title,
            abstract=paper.abstract
        )
        return await self.llm.generate(prompt, max_tokens=100)
    
    async def _extract_contributions(
        self, 
        paper: PaperDocument
    ) -> List[str]:
        """핵심 기여점 추출"""
        prompt = self.prompts.build_contributions_prompt(
            abstract=paper.abstract,
            introduction=self._get_section(paper, "introduction")
        )
        response = await self.llm.generate(prompt, max_tokens=500)
        return self._parse_contributions(response)
    
    async def _explain_equations(
        self, 
        equations: List[Equation]
    ) -> List[dict]:
        """주요 수식 설명"""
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
```

### 5.2 인용 관계 시각화

```python
# src/features/citation_graph.py
from dataclasses import dataclass
from typing import List, Dict, Optional
import networkx as nx
import requests


@dataclass
class CitationNode:
    """인용 그래프 노드"""
    paper_id: str
    title: str
    authors: List[str]
    year: int
    citation_count: int
    importance_score: float


@dataclass
class CitationGraph:
    """인용 관계 그래프"""
    graph: nx.DiGraph
    nodes: List[CitationNode]
    importance_scores: Dict[str, float]
    clusters: List[List[str]]


class CitationGraphBuilder:
    """논문 인용 관계 그래프 생성"""
    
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
        """인용 관계 그래프 구축"""
        
        graph = nx.DiGraph()
        
        # 1. 중심 논문 정보 가져오기
        center_paper = await self._fetch_paper(paper_id)
        graph.add_node(
            paper_id,
            **self._paper_to_node_attrs(center_paper)
        )
        
        # 2. 참조 논문 (이 논문이 인용한 논문)
        references = await self._fetch_references(paper_id, max_citations)
        for ref in references:
            graph.add_node(ref["paperId"], **self._paper_to_node_attrs(ref))
            graph.add_edge(paper_id, ref["paperId"], type="cites")
        
        # 3. 인용 논문 (이 논문을 인용한 논문)
        citations = await self._fetch_citations(paper_id, max_citations)
        for citing in citations:
            graph.add_node(
                citing["paperId"], 
                **self._paper_to_node_attrs(citing)
            )
            graph.add_edge(citing["paperId"], paper_id, type="cited_by")
        
        # 4. 중요도 계산 (PageRank)
        importance = nx.pagerank(graph)
        
        # 5. 클러스터 탐지
        clusters = self._detect_clusters(graph)
        
        return CitationGraph(
            graph=graph,
            nodes=self._extract_nodes(graph),
            importance_scores=importance,
            clusters=clusters
        )
    
    async def _fetch_paper(self, paper_id: str) -> dict:
        """Semantic Scholar API로 논문 정보 조회"""
        url = f"{self.SEMANTIC_SCHOLAR_API}/paper/{paper_id}"
        params = {
            "fields": "title,authors,year,citationCount,abstract"
        }
        response = requests.get(url, params=params, headers=self.headers)
        return response.json()
    
    async def _fetch_references(
        self, 
        paper_id: str, 
        limit: int
    ) -> List[dict]:
        """참조 논문 목록 조회"""
        url = f"{self.SEMANTIC_SCHOLAR_API}/paper/{paper_id}/references"
        params = {
            "fields": "title,authors,year,citationCount",
            "limit": limit
        }
        response = requests.get(url, params=params, headers=self.headers)
        return [r["citedPaper"] for r in response.json().get("data", [])]
    
    async def _fetch_citations(
        self, 
        paper_id: str, 
        limit: int
    ) -> List[dict]:
        """인용 논문 목록 조회"""
        url = f"{self.SEMANTIC_SCHOLAR_API}/paper/{paper_id}/citations"
        params = {
            "fields": "title,authors,year,citationCount",
            "limit": limit
        }
        response = requests.get(url, params=params, headers=self.headers)
        return [c["citingPaper"] for c in response.json().get("data", [])]
    
    def _detect_clusters(self, graph: nx.DiGraph) -> List[List[str]]:
        """커뮤니티/클러스터 탐지"""
        # Louvain 알고리즘 사용
        undirected = graph.to_undirected()
        from community import community_louvain
        partition = community_louvain.best_partition(undirected)
        
        clusters = {}
        for node, cluster_id in partition.items():
            if cluster_id not in clusters:
                clusters[cluster_id] = []
            clusters[cluster_id].append(node)
        
        return list(clusters.values())
    
    def export_for_visualization(
        self, 
        citation_graph: CitationGraph
    ) -> dict:
        """시각화를 위한 JSON 형식으로 내보내기"""
        nodes = []
        for node_id in citation_graph.graph.nodes():
            attrs = citation_graph.graph.nodes[node_id]
            nodes.append({
                "id": node_id,
                "label": attrs.get("title", ""),
                "size": citation_graph.importance_scores.get(node_id, 0.1) * 100,
                **attrs
            })
        
        edges = []
        for source, target, attrs in citation_graph.graph.edges(data=True):
            edges.append({
                "source": source,
                "target": target,
                "type": attrs.get("type", "cites")
            })
        
        return {"nodes": nodes, "edges": edges}
```

---

## 6. 평가 지표

### 6.1 자동 평가 메트릭

```python
# src/fine_tuning/evaluator.py
from typing import Dict, List
from dataclasses import dataclass
import numpy as np
from rouge_score import rouge_scorer
from bert_score import score as bert_score


@dataclass
class EvaluationResults:
    """평가 결과"""
    summarization_metrics: Dict[str, float]
    qa_metrics: Dict[str, float]
    latex_metrics: Dict[str, float]
    latency_metrics: Dict[str, float]
    overall_score: float


class ModelEvaluator:
    """파인튜닝 모델 성능 평가"""
    
    def __init__(self, model, tokenizer):
        self.model = model
        self.tokenizer = tokenizer
        self.rouge_scorer = rouge_scorer.RougeScorer(
            ['rouge1', 'rouge2', 'rougeL'], 
            use_stemmer=True
        )
        
    def evaluate(
        self, 
        test_data: List[dict]
    ) -> EvaluationResults:
        """종합 평가 수행"""
        
        results = EvaluationResults(
            summarization_metrics=self._evaluate_summarization(test_data),
            qa_metrics=self._evaluate_qa(test_data),
            latex_metrics=self._evaluate_latex(test_data),
            latency_metrics=self._evaluate_latency(test_data),
            overall_score=0.0
        )
        
        # 종합 점수 계산
        results.overall_score = self._calculate_overall(results)
        
        return results
    
    def _evaluate_summarization(
        self, 
        test_data: List[dict]
    ) -> Dict[str, float]:
        """요약 품질 평가"""
        
        predictions = []
        references = []
        
        for sample in test_data:
            if sample.get("task") != "summarization":
                continue
            pred = self._generate(sample["input"])
            predictions.append(pred)
            references.append(sample["output"])
        
        # ROUGE 점수
        rouge_scores = self._compute_rouge(predictions, references)
        
        # BERTScore
        P, R, F1 = bert_score(
            predictions, 
            references, 
            lang="en"
        )
        
        return {
            "rouge_1": rouge_scores["rouge1"],
            "rouge_2": rouge_scores["rouge2"],
            "rouge_l": rouge_scores["rougeL"],
            "bertscore_f1": float(F1.mean()),
            "bertscore_precision": float(P.mean()),
            "bertscore_recall": float(R.mean())
        }
    
    def _evaluate_qa(
        self, 
        test_data: List[dict]
    ) -> Dict[str, float]:
        """Q&A 정확도 평가"""
        
        exact_matches = []
        f1_scores = []
        faithfulness_scores = []
        
        for sample in test_data:
            if sample.get("task") != "qa":
                continue
                
            pred = self._generate(sample["input"])
            ref = sample["output"]
            
            # Exact Match
            exact_matches.append(
                1.0 if self._normalize(pred) == self._normalize(ref) else 0.0
            )
            
            # Token F1
            f1_scores.append(self._compute_f1(pred, ref))
            
            # Faithfulness (컨텍스트 기반)
            if "context" in sample:
                faithfulness_scores.append(
                    self._compute_faithfulness(pred, sample["context"])
                )
        
        return {
            "exact_match": np.mean(exact_matches),
            "f1_score": np.mean(f1_scores),
            "faithfulness": np.mean(faithfulness_scores) if faithfulness_scores else 0.0
        }
    
    def _evaluate_latex(
        self, 
        test_data: List[dict]
    ) -> Dict[str, float]:
        """수식 설명 품질 평가"""
        
        correctness_scores = []
        
        for sample in test_data:
            if sample.get("task") != "latex_explanation":
                continue
                
            pred = self._generate(sample["input"])
            ref = sample["output"]
            
            # 수식 정확성 (변수 추출)
            pred_vars = self._extract_variables(pred)
            ref_vars = self._extract_variables(ref)
            correctness = len(pred_vars & ref_vars) / max(len(ref_vars), 1)
            correctness_scores.append(correctness)
        
        return {
            "correctness": np.mean(correctness_scores),
            "completeness": self._evaluate_completeness(test_data)
        }
    
    def _evaluate_latency(
        self, 
        test_data: List[dict],
        n_samples: int = 100
    ) -> Dict[str, float]:
        """응답 속도 평가"""
        import time
        
        latencies = []
        samples = test_data[:n_samples]
        
        for sample in samples:
            start = time.time()
            _ = self._generate(sample["input"])
            latencies.append(time.time() - start)
        
        return {
            "p50_ms": np.percentile(latencies, 50) * 1000,
            "p95_ms": np.percentile(latencies, 95) * 1000,
            "p99_ms": np.percentile(latencies, 99) * 1000,
            "mean_ms": np.mean(latencies) * 1000
        }
```

### 6.2 휴먼 평가 기준

| 평가 항목 | 설명 | 점수 범위 | 가중치 |
|----------|------|----------|--------|
| **정확성 (Accuracy)** | 논문 내용과 일치 여부 | 1-5 | 30% |
| **완전성 (Completeness)** | 핵심 정보 포함 여부 | 1-5 | 25% |
| **명확성 (Clarity)** | 이해하기 쉬운 설명 | 1-5 | 25% |
| **유용성 (Usefulness)** | 실제 연구에 도움 되는 정도 | 1-5 | 20% |

### 6.3 베이스라인 대비 목표

| 메트릭 | Base LLM | 파인튜닝 목표 | 개선율 |
|--------|----------|--------------|--------|
| ROUGE-L | 0.35 | 0.45 | +28% |
| BERTScore F1 | 0.72 | 0.82 | +14% |
| Q&A F1 | 0.60 | 0.75 | +25% |
| 수식 정확도 | 0.55 | 0.80 | +45% |
| 휴먼 평가 평균 | 3.2 | 4.2 | +31% |

---

## 7. 개발 로드맵

### Phase 1: 기반 구축 (4주)

```
Week 1-2: PDF 파싱 & 데이터 파이프라인
├── Day 1-3: pdfplumber 기반 텍스트 추출기 구현
├── Day 4-5: LaTeX 수식 추출기 (regex + nougat)
├── Day 6-8: 섹션 분류기 (Introduction, Method 등)
├── Day 9-10: 메타데이터 파서 (저자, 제목, arXiv ID)
└── Day 11-14: 단위 테스트 및 버그 수정

Week 3-4: RAG 시스템 구축
├── Day 15-17: Chroma 벡터 DB 설정
├── Day 18-20: 청킹 전략 실험 (고정 크기 vs 시맨틱)
├── Day 21-23: 임베딩 모델 비교 (Ada-002 vs BGE-M3)
├── Day 24-26: 하이브리드 검색 (Dense + BM25) 구현
└── Day 27-28: 검색 품질 평가
```

### Phase 2: 파인튜닝 (4주)

```
Week 5-6: 학습 데이터 구축
├── Day 29-32: arXiv 논문 수집 (CS.AI, CS.LG, CS.CL)
├── Day 33-36: GPT-4로 Q&A 데이터 생성 (15,000개)
├── Day 37-40: 요약 데이터 생성 (10,000개)
└── Day 41-42: 수식 설명 데이터 생성 (5,000개)

Week 7-8: 모델 학습 & 평가
├── Day 43-46: QLoRA 파인튜닝 (Llama 3.1 8B)
├── Day 47-50: 하이퍼파라미터 튜닝
├── Day 51-54: 성능 비교 (Base vs Fine-tuned)
└── Day 55-56: 프롬프트 최적화
```

### Phase 3: 서비스 개발 (4주)

```
Week 9-10: 핵심 기능 구현
├── Day 57-60: 5분 이해하기 기능
├── Day 61-64: 인용 그래프 시각화
├── Day 65-68: 관련 논문 추천 시스템
└── Day 69-70: 기능 통합 테스트

Week 11-12: UI & 배포
├── Day 71-74: Streamlit 멀티페이지 앱
├── Day 75-78: FastAPI 백엔드 구현
├── Day 79-82: Docker 컨테이너화
└── Day 83-84: AWS/GCP 배포
```

### 마일스톤 체크포인트

| 주차 | 마일스톤 | 성공 기준 |
|-----|---------|----------|
| 2주차 | PDF 파싱 완료 | 테스트 논문 100개 파싱 성공률 95% |
| 4주차 | RAG 프로토타입 | 검색 정확도 MRR@10 > 0.7 |
| 6주차 | 학습 데이터 완성 | 30,000개 고품질 데이터셋 |
| 8주차 | 파인튜닝 완료 | Base 대비 ROUGE-L +20% |
| 10주차 | 핵심 기능 완성 | 3개 차별화 기능 동작 |
| 12주차 | 서비스 런칭 | MVP 배포 완료 |

---

## 8. 기술 스택

### 8.1 핵심 기술

| 분류 | 기술 | 용도 |
|-----|------|------|
| **언어** | Python 3.11+ | 메인 개발 언어 |
| **PDF 처리** | pdfplumber, PyMuPDF | 텍스트 추출 |
| **수식 OCR** | nougat | LaTeX 수식 인식 |
| **임베딩** | OpenAI Ada-002, BGE-M3 | 문서 임베딩 |
| **벡터 DB** | Chroma (로컬), Pinecone (프로덕션) | 벡터 저장/검색 |
| **LLM** | Llama 3.1 8B, GPT-4o | 텍스트 생성 |
| **파인튜닝** | Unsloth, PEFT, TRL | 효율적 학습 |
| **백엔드** | FastAPI, Pydantic | API 서버 |
| **프론트엔드** | Streamlit | 웹 UI |
| **캐싱** | Redis | 응답 캐싱 |
| **시각화** | Plotly, NetworkX | 그래프 시각화 |

### 8.2 인프라

| 분류 | 기술 | 용도 |
|-----|------|------|
| **컨테이너** | Docker, Docker Compose | 컨테이너화 |
| **오케스트레이션** | Kubernetes (선택) | 스케일링 |
| **클라우드** | AWS (EC2, S3, Lambda) | 호스팅 |
| **CI/CD** | GitHub Actions | 자동 배포 |
| **모니터링** | Prometheus, Grafana | 메트릭 수집 |
| **로깅** | ELK Stack | 로그 관리 |

### 8.3 개발 도구

| 분류 | 기술 |
|-----|------|
| **패키지 관리** | Poetry, uv |
| **코드 품질** | Ruff, Black, mypy |
| **테스트** | pytest, pytest-asyncio |
| **문서화** | Sphinx, MkDocs |
| **버전 관리** | Git, GitHub |

---

## 부록

### A. 환경 설정

```bash
# 1. 저장소 클론
git clone https://github.com/username/ai-paper-assistant.git
cd ai-paper-assistant

# 2. 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. 의존성 설치
uv pip install -r requirements.txt

# 4. 환경 변수 설정
cp .env.example .env
# .env 파일 편집하여 API 키 입력

# 5. 벡터 DB 초기화
python scripts/setup_vectordb.py

# 6. 애플리케이션 실행
streamlit run app/streamlit_app.py
```

### B. API 엔드포인트

| 메서드 | 엔드포인트 | 설명 |
|--------|-----------|------|
| POST | `/api/v1/upload` | PDF 업로드 |
| GET | `/api/v1/papers/{paper_id}` | 논문 정보 조회 |
| POST | `/api/v1/papers/{paper_id}/analyze` | 논문 분석 |
| POST | `/api/v1/papers/{paper_id}/qa` | Q&A |
| GET | `/api/v1/papers/{paper_id}/summary` | 요약 조회 |
| GET | `/api/v1/papers/{paper_id}/citations` | 인용 그래프 |

### C. 참고 자료

- [RAG 논문](https://arxiv.org/abs/2005.11401) - Retrieval-Augmented Generation
- [LoRA 논문](https://arxiv.org/abs/2106.09685) - Low-Rank Adaptation
- [QLoRA 논문](https://arxiv.org/abs/2305.14314) - Quantized LLM Fine-tuning
- [Semantic Scholar API](https://api.semanticscholar.org/) - 인용 데이터
- [Hugging Face PEFT](https://huggingface.co/docs/peft) - 파인튜닝 라이브러리
- [Unsloth](https://github.com/unslothai/unsloth) - 빠른 파인튜닝

---

*문서 버전: 1.0*  
*최종 업데이트: 2026-01-12*
