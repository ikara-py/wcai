from langchain_huggingface import HuggingFaceEmbeddings
from functools import lru_cache

MODEL_NAME = "BAAI/bge-small-en-v1.5"


@lru_cache
def get_embedding_model() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(
        model_name = MODEL_NAME,
        model_kwargs = {'device': 'cpu'},
        encode_kwargs = {'normalize_embeddings': True},
        query_encode_kwargs = {'prompt': 'Represent this sentence for searching relevant passages:'}  
    )

