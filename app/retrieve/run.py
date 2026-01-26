from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from dotenv import load_dotenv
from app.core.config import VECTOR_DB_DIR

load_dotenv()

def load_vectorstore():
    embeddings=OpenAIEmbeddings()
    vectorstore=FAISS.load_local(
        VECTOR_DB_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstore

def retrieve(query: str, k: int=3):
    vectorstore = load_vectorstore()
    retriever= vectorstore.as_retriever(search_kwargs={"k": k})
    docs = retriever.invoke(query)
    return docs

if __name__ == "__main__":
    query = "De qué trata el documento?"
    docs = retrieve(query)

    for i, doc in enumerate(docs, 1):
        print(f"\n-- Documento {i} ---")
        print(doc.page_content)
