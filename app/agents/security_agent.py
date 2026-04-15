from langchain_core.prompts import ChatPromptTemplate
from model import llm
from prompts import SECURITY_PROMPT

security_chain = ChatPromptTemplate.from_template(SECURITY_PROMPT) | llm

def security_agent(state):
    response = security_chain.invoke({
        "language": state["language"],
        "code_snippet": state["code_snippet"]
    })
    
    return {"security_review": response.content}