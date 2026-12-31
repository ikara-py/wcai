from langchain_chroma import Chroma
from src.retrieval.vector_store import get_vector_store
from src.config.settings import get_settings

def get_retriever():
    vector_store = get_vector_store()
    
    retriever = vector_store.as_retriever(
        search_type = get_settings().SEARCH_TYPE,
        search_kwargs = {'k':get_settings().TOP_K, 'score_threshold': get_settings().RELEVANCE_THRESHOLD}
    )
    
    return retriever

