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
    

@lru_cache
def get_settings() -> Settings:
    return Settings()
