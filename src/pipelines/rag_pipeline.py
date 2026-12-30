from src.retrieval.retriever import get_retriever
from src.generation.answer import generate_answer


def retrieve_documents(question:str):
    retriever = get_retriever()
    documents = retriever.invoke(question)
    return documents

def build_context(documents) -> str:
    context_parts = []
    
    for document in documents:
        article = document.metadata['article']
        title = document.metadata['title']
        pages = document.metadata['pages']
        content = document.page_content
        
        context_part = f'''
        Article {article}: {title}
        Pages: {pages}
        
        {content}
        '''
        
        context_parts.append(context_part)
         
    return '\n\n'.join(context_parts)


# def ask_question(question:str) -> str:
#     documents = retrieve_documents(question)
    
#     if not documents:
#         return "I couldn't find relevant information in the FIFA regulations."
    
#     context = build_context(documents)
    
#     answer = generate_answer(context, question)
    
#     return answer


def ask_question(question: str) -> dict:
    documents = retrieve_documents(question)

    if not documents:
        return {
            "answer": "I couldn't find relevant information in the FIFA regulations.",
            "sources": []
        }

    context = build_context(documents)
    answer = generate_answer(context, question)
    sources = build_sources(documents)

    return {
        "answer": answer,
        "sources": sources
    }




def build_sources(documents) -> list[dict]:
    sources = []
    seen = set()
    
    for document in documents:
        article = document.metadata['article']
        title = document.metadata['title']
        pages = document.metadata['pages']
        
        source_key = (article, tuple(pages))
        
        if source_key not in seen:
            seen.add(source_key)
            
            sources.append({
                'article': article,
                'title':title,
                'pages': pages
            })
            
    return sources