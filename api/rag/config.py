from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2]

DOCS_DIR = BASE_DIR / "data" / "docs"

VECTOR_DB_DIR = BASE_DIR / "vectorstore"
VECTOR_DB_DIR.mkdir(exist_ok=True) 

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


