from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache 
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file =(PROJECT_ROOT / '.env'),
        env_file_encoding='utf-8',
        extra='ignore'
    )
    
    GOOGLE_API_KEY: str
    PDF_PATH: str = str(PROJECT_ROOT / "data" / "raw" / "FWC26_regulations_EN.pdf")
    # PDF_PATH: str = "../data/raw/FWC26_regulations_EN.pdf"
    CHROMA_DB_PATH: str = "storage/chroma_db"
    
    TOKENIZER_NAME = "BAAI/bge-small-en-v1.5"
    CHUNK_SIZE = 350
    CHUNK_OVERLAP = 50

    MODEL_NAME = "gemini-3.5-flash-lite"
    COLLECTION_NAME = "worldcup_regulations"
    
    TOP_K = 4
    RELEVANCE_THRESHOLD = 0.73
    SEARCH_TYPE = 'similarity_score_threshold'
    
    EMBEDDING_MODEL_NAME = "BAAI/bge-small-en-v1.5"

@lru_cache
def get_settings() -> Settings:
    return Settings()
