from langchain_core.prompts import ChatPromptTemplate
from app.model import llm
from prompts import AGGREGATOR_PROMPT

aggregator_chain = ChatPromptTemplate.from_template(AGGREGATOR_PROMPT) | llm

def aggregator_agent(state):
    response = aggregator_chain.invoke({
        "code_snippet": state["code_snippet"],
        "security_review": state.get("security_review", ""),
        "style_review": state.get("style_review", ""),
        "logic_review": state.get("logic_review", "")
    })
    
    state["final_report"] = response.content
    return state