import os
from typing import List
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

class VectorStore:
    def __init__(self):
        # Using a small, fast model for embeddings
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        
        # Initializing with some dummy company data
        self.initialize_mock_data()

    def initialize_mock_data(self):
        company_data = [
            "AADA-BOT is an AI customer support assistant built for handling natural language queries.",
            "Our support hours are 9 AM to 6 PM, Monday to Friday.",
            "Users can integrate AADA-BOT with ServiceNow and other enterprise tools.",
            "The refund policy allows for full refunds within 30 days of purchase.",
            "Password resets can be requested through the security portal.",
            "AADA-BOT uses RAG (Retrieval-Augmented Generation) for accurate answers."
        ]
        self.add_documents(company_data)

    def add_documents(self, documents: List[str]):
        self.documents.extend(documents)
        embeddings = self.model.encode(documents)
        
        dimension = embeddings.shape[1]
        if self.index is None:
            self.index = faiss.IndexFlatL2(dimension)
        
        self.index.add(np.array(embeddings).astype('float32'))

    def search(self, query: str, top_k: int = 3):
        if self.index is None or not self.documents:
            return []
            
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding).astype('float32'), top_k)
        
        results = []
        for i in range(len(indices[0])):
            idx = indices[0][i]
            if idx != -1:
                results.append(self.documents[idx])
        return results

# Singleton instance
vector_store = VectorStore()
