"""Minimal LangGraph experiment.

Flow:
    Input -> ask_llm -> Response

Run:
    export GOOGLE_API_KEY="your-key"
    python notebooks/experiments.py
"""

from __future__ import annotations

from typing import Any

from langchain_core.messages import HumanMessage
from langgraph.graph import START, END, MessagesState, StateGraph

from llm import get_llm


llm = get_llm("gemini-flash-lite")


def ask_llm(state: MessagesState) -> dict[str, Any]:
    """Send the current message history to the LLM and append the reply."""
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


builder = StateGraph(MessagesState)
builder.add_node("ask_llm", ask_llm)
builder.add_edge(START, "ask_llm")
builder.add_edge("ask_llm", END)

graph = builder.compile()


if __name__ == "__main__":
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content="Explain in 3 lines what LangGraph does.")
            ]
        }
    )

    for message in result["messages"]:
        print(f"{message.type.upper()}: {message.content}\n")
