from langchain_chroma import Chroma

from src.config.settings import get_settings
from src.embeddings.embedding_model import get_embedding_model




def get_vector_store() -> Chroma:
    settings = get_settings()

    vector_store = Chroma(
        collection_name=get_settings().COLLECTION_NAME,
        embedding_function=get_embedding_model(),
        persist_directory=settings.CHROMA_DB_PATH,
        collection_metadata={"hnsw:space": "cosine"}
    )

    return vector_store