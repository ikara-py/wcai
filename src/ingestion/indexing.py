from src.ingestion.document_loader import load_pdf
from src.ingestion.preprocessing import preprocess_documents
from src.ingestion.chunking import extract_articles, chunk_articles
from src.retrieval.vector_store import get_vector_store

def prepare_documents():
    documents = load_pdf()
    documents = preprocess_documents(documents)
    articles = extract_articles(documents)
    
    chunks = chunk_articles(articles)
    
    return chunks



def index_documents():
    chunks = prepare_documents()

    vector_store = get_vector_store()
    vector_store.delete_collection()
    vector_store = get_vector_store()
    vector_store.add_documents(chunks)
    
    return vector_store

