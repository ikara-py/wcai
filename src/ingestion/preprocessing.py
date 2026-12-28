import re
from langchain_core.documents import Document


def preprocess_documents(documents: list[Document]) -> list[Document]:
    cleaned_documnets  = []
    
    for document in documents:
        text = document.page_content
        text = text.strip()
        text = re.sub(r" {2,}", " ", text)
        lines = text.splitlines()
        clean_lines = [line.strip() for line in lines]
        text = '\n'.join(clean_lines)
        text = re.sub(r"\n{3,}", "\n\n", text)
        
        cleaned_documnets.append(Document(
            page_content= text,
            metadata=document.metadata
        ))
        
    return cleaned_documnets