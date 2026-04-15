from langgraph.graph import StateGraph, START, END
from state import ReviewState
from agents.logic_agent import logic_agent
from agents.style_agent import style_agent
from agents.security_agent import security_agent
from agents.aggregator_agent import aggregator_agent

def build_graph():
    builder = StateGraph(ReviewState)

    builder.add_node("security_agent", security_agent)
    builder.add_node("style_agent", style_agent)
    builder.add_node("logic_agent", logic_agent)
    builder.add_node("aggregator_agent", aggregator_agent)

    builder.add_edge(START, "security_agent")
    builder.add_edge(START, "style_agent")
    builder.add_edge(START, "logic_agent")

    builder.add_edge("security_agent", "aggregator_agent")
    builder.add_edge("style_agent", "aggregator_agent")
    builder.add_edge("logic_agent", "aggregator_agent")

    builder.add_edge("aggregator_agent", END)

    return builder.compile()