from langchain_chroma import Chroma
from src.retrieval.vector_store import get_vector_store


TOP_K = 4
RELEVANCE_THRESHOLD = 0.73
SEARCH_TYPE = 'similarity_score_threshold'
def get_retriever():
    vector_store = get_vector_store()
    
    retriever = vector_store.as_retriever(
        search_type = SEARCH_TYPE,
        search_kwargs = {'k':TOP_K, 'score_threshold': RELEVANCE_THRESHOLD}
    )
    
    return retriever

