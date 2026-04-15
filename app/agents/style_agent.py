from langchain_core.prompts import ChatPromptTemplate
from model import llm
from prompts import STYLE_PROMPT

style_chain = ChatPromptTemplate.from_template(STYLE_PROMPT) | llm

def style_agent(state):
    response = style_chain.invoke({
        "language": state["language"],
        "code_snippet": state["code_snippet"]
    })
    return {"style_review": response.content}