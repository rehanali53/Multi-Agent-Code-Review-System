from langchain_core.prompts import ChatPromptTemplate
from model import llm
from prompts import LOGIC_PROMPT

logic_chain = ChatPromptTemplate.from_template(LOGIC_PROMPT) | llm

def logic_agent(state):
    response = logic_chain.invoke({
        "language": state["language"],
        "code_snippet": state["code_snippet"]
    })
    
    return {"logic_review": response.content}