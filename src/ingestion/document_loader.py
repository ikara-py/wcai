from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document
from src.config.settings import get_settings


def load_pdf() -> list[Document]:
    settings = get_settings()
    pdf_path = Path(settings.PDF_PATH)

    if not pdf_path.exists():
        raise FileNotFoundError('pdf file is mising')

    documents = []
    reader = PdfReader(pdf_path)
    
    for page_index in range(7, 72):
        page = reader.pages[page_index]
        text = page.extract_text() or ''
        
        document = Document(page_content=text,
                 metadata={'page':page_index + 1})
        documents.append(document)
    
    return documents
        
        