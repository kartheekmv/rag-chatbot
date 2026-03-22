from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.llms import Ollama

from app.core.config import settings

class RAGService:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )

        self.db = FAISS.load_local(
            settings.VECTOR_DB_PATH,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        self.llm = Ollama(model=settings.MODEL_NAME)

    def query(self, question: str):
        docs = self.db.similarity_search(question, k=settings.TOP_K)

        context = "\n\n".join([d.page_content for d in docs])

        prompt = f"""
    You are an interview assistant.
    Answer ONLY using the context.
    If unsure, say "I don't know".

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

        response = self.llm(prompt)

        results = []
        for d in docs:
            results.append({
                "source": d.metadata.get("source", "unknown"),
                "content": d.page_content[:300]  # snippet
            })

        return {
            "answer": response,
            "sources": results
        }