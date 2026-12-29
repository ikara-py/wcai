import re
from langchain_core.documents import Document


def preprocess_documents(documents: list[Document]) -> list[Document]:
    cleaned_documents  = []
    
    for document in documents:
        text = document.page_content
        text = text.strip()
        text = re.sub(r" {2,}", " ", text)
        lines = text.splitlines()
        clean_lines = [line.strip() for line in lines if line.strip() != str(document.metadata["page"])]
        text = '\n'.join(clean_lines)
        text = re.sub(r"\n{3,}", "\n\n", text)
        
        cleaned_documents.append(Document(
            page_content= text,
            metadata=document.metadata
        ))
        
    return cleaned_documents