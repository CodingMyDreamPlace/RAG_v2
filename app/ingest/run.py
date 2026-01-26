from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from dotenv import load_dotenv
from app.core.config import DOCS_DIR, VECTOR_DB_DIR, CHUNK_SIZE, CHUNK_OVERLAP

load_dotenv()

def load_documents():
    documents = []
    for file_path in DOCS_DIR.glob("*.txt"):
        loader = TextLoader(str(file_path), encoding="utf-8")
        documents.extend(loader.load())
    return documents

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = CHUNK_SIZE,
        chunk_overlap = CHUNK_OVERLAP
        )
    return splitter.split_documents(documents)

def create_vectorstore(chunks):
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(chunks,embeddings)
    vectorstore.save_local(VECTOR_DB_DIR)
    
def ingest():
    documents = load_documents()
    chunks = split_documents(documents)
    create_vectorstore(chunks)

    print(f"Documentos cargados: {len(documents)}")
    print(f"Chunks creados: {len(chunks)}")

if __name__ == "__main__":
    ingest()

