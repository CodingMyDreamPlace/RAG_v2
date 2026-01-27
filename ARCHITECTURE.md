# RAG v2

This repository evolves RAG_v1 into a production-ready system.

Key goals:
- Docker-first execution
- Environment-based configuration
- Clear separation between ingest and retrieve


## Ingest Service (Dockerized)

The ingest pipeline is executed as a one-shot Docker container.

Flow:
- Load documents from `/data/docs`
- Chunk text
- Generate embeddings using OpenAI
- Persist FAISS vectorstore

Execution:
docker build -t rag-ingest .
docker run --env-file .env rag-ingest