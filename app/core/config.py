import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    MODEL_NAME = os.getenv("MODEL_NAME", "llama3")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
    VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH")
    DOCS_PATH = os.getenv("DOCS_PATH")
    TOP_K = int(os.getenv("TOP_K", 4))

settings = Settings()