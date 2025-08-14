# backend/core/VectorStore.py

from langchain_community.vectorstores import Chroma
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
import json, os
from dotenv import load_dotenv

class BookRetriever:
    def __init__(self):
        load_dotenv()  # încarcă OPENAI_API_KEY din .env
        self.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        self.vectorstore = self._load_or_create_vectorstore()

    def _load_or_create_vectorstore(self):
        persist_dir = "backend/vector_db"

        if os.path.exists(persist_dir):
            return Chroma(persist_directory=persist_dir, embedding_function=self.embeddings)

        # Inițializare din json
        with open("backend/data/book_summaries.json", encoding="utf-8") as f:
            data = json.load(f)

        docs = [
            Document(page_content=entry["short"], metadata={"title": title})
            for title, entry in data.items()
        ]
        return Chroma.from_documents(docs, embedding=self.embeddings, persist_directory=persist_dir)

    def retrieve(self, query: str):
        return self.vectorstore.similarity_search(query, k=1)
