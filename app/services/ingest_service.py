from langchain.document_loaders import DirectoryLoader, PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

from app.core.config import settings

def ingest():
    pdf_loader = DirectoryLoader(settings.DOCS_PATH, glob="**/*.pdf", loader_cls=PyPDFLoader)
    md_loader = DirectoryLoader(settings.DOCS_PATH, glob="**/*.md", loader_cls=TextLoader)

    docs = pdf_loader.load() + md_loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name=settings.EMBEDDING_MODEL
    )

    db = FAISS.from_documents(chunks, embeddings)
    db.save_local(settings.VECTOR_DB_PATH)