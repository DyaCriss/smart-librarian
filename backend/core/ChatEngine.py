# backend/ChatEngine.py
from backend.core.VectorStore import BookRetriever
from backend.tools.summary_tool import get_summary_by_title



class ChatEngine:
    def __init__(self):
        self.retriever = BookRetriever()

    def get_recommendation(self, user_input: str):
        docs = self.retriever.retrieve(user_input)
        if not docs:
            return "Nu am găsit o recomandare potrivită.", ""

        title = docs[0].metadata.get("title", "necunoscut")
        response = f"Îți recomand cartea **{title}**."
        summary = get_summary_by_title(title)
        return response, summary
