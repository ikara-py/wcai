from langchain_huggingface import HuggingFaceEmbeddings
from functools import lru_cache
from src.config.settings import get_settings


@lru_cache
def get_embedding_model() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(
        model_name = get_settings().EMBEDDING_MODEL_NAME,
        model_kwargs = {'device': 'cpu'},
        encode_kwargs = {'normalize_embeddings': True},
        query_encode_kwargs = {'prompt': 'Represent this sentence for searching relevant passages:'}  
    )

