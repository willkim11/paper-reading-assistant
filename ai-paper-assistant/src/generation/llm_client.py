from abc import ABC, abstractmethod
from typing import Optional
import os
from openai import AsyncOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LLMClient(ABC):
    """Abstract base class for LLM clients."""
    
    @abstractmethod
    async def generate(self, prompt: str, max_tokens: int = 500, temperature: float = 0.0) -> str:
        pass


class OpenAIClient(LLMClient):
    """OpenAI API Client"""
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            # We don't raise error here to allow app to start, but warn
            print("Warning: OPENAI_API_KEY not found in environment variables.")
            self.client = None
        else:
            self.client = AsyncOpenAI(api_key=self.api_key)
        
    async def generate(self, prompt: str, max_tokens: int = 500, temperature: float = 0.0) -> str:
        if not self.client:
            return "Error: OPENAI_API_KEY is not set. Please add it to your .env file."
            
        try:
            response = await self.client.chat.completions.create(
                model=os.getenv("LLM_MODEL", "gpt-4o"),
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
                temperature=temperature
            )
            return response.choices[0].message.content or ""
        except Exception as e:
            return f"Error communicating with OpenAI: {str(e)}"
