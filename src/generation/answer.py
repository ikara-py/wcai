from src.generation.llm import get_llm
from src.generation.prompt import get_prompt

def generate_answer(context:str, question:str) -> str:
    llm = get_llm()
    prompt = get_prompt()
    
    chain = prompt | llm
    
    response = chain.invoke({
        'context': context,
        'question': question
    })
    
    return response.text