import os
import requests
from typing import List, Dict
from duckduckgo_search import DDGS
from vector_store import vector_store

class AIEngine:
    def __init__(self):
        self.model_name = "gpt-3.5-turbo" # Defaulting to GPT-3.5
        self.api_key = os.getenv("OPENAI_API_KEY", "mock_key")

    def rewrite_prompt(self, user_query: str) -> str:
        """
        NLP to process and rephrase the question for better search/generation.
        In a real scenario, this would call an LLM.
        """
        # Simple mock rephrasing for demonstration
        return f"Please provide a detailed answer regarding: {user_query}"

    def web_search(self, query: str) -> List[str]:
        """
        Performs AI search using DuckDuckGo.
        """
        results = []
        try:
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=3):
                    results.append(r['body'])
        except Exception as e:
            print(f"Web search error: {e}")
            results.append("Could not perform web search at this time.")
        return results

    def generate_answer(self, user_query: str) -> Dict:
        """
        Combines RAG (Vector Search) and Web Search to generate a GPT response.
        """
        # 1. Prompt Rewrite
        rewritten_query = self.rewrite_prompt(user_query)
        
        # 2. RAG Search (Internal Knowledge)
        internal_context = vector_store.search(user_query)
        
        # 3. Web Search (External Knowledge)
        external_context = self.web_search(user_query)
        
        # Combine context
        context = "\n".join(internal_context + external_context)
        
        # 4. GPT Generation (Mocked for now)
        # In production: response = openai.ChatCompletion.create(...)
        final_answer = f"Based on our internal data and web findings: {rewritten_query}. \n\nContext used:\n{context}"
        
        return {
            "answer": final_answer,
            "rewritten_query": rewritten_query,
            "context_used": internal_context + external_context
        }

ai_engine = AIEngine()
