from langchain_core.prompts import ChatPromptTemplate
from app.model import llm
from prompts import LOGIC_PROMPT

logic_chain = ChatPromptTemplate.from_template(LOGIC_PROMPT) | llm

def logic_agent(state):
    response = logic_chain.invoke({
        "language": state["language"],
        "code_snippet": state["code_snippet"]
    })
    
    state["logic_review"] = response.content
    return state