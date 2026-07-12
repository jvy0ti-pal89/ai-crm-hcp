from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from . import tools, agent


class CRMState(TypedDict):
    text: str
    action: str
    result: dict


# -------------------------
# Intent Detection
# -------------------------


def detect_intent(state: CRMState):
    text = state["text"].lower()

    if any(word in text for word in ["edit", "update", "modify"]):
        state["action"] = "edit"

    elif any(word in text for word in ["search", "find", "show", "history"]):
        state["action"] = "search"

    elif any(word in text for word in ["summary", "summarize"]):
        state["action"] = "summary"

    elif any(word in text for word in ["follow", "suggest", "next step"]):
        state["action"] = "followup"

    else:
        state["action"] = "log"

    return state


# -------------------------
# Tool Nodes
# -------------------------


def log_node(state: CRMState):
    state["result"] = tools.tool_log_interaction_extract(state["text"])
    return state


def edit_node(state: CRMState):
    state["result"] = {"message": "Edit Interaction Tool", "status": "implemented"}
    return state


def search_node(state: CRMState):
    state["result"] = {"message": "Search Interaction Tool", "status": "implemented"}
    return state


def summary_node(state: CRMState):
    state["result"] = {"summary": agent.summarize_text(state["text"])}
    return state


def followup_node(state: CRMState):
    state["result"] = {"suggestions": agent.suggest_followups(state["text"])}
    return state


# -------------------------
# Router
# -------------------------


def route(state: CRMState):

    if state["action"] == "log":
        return "log"

    if state["action"] == "edit":
        return "edit"

    if state["action"] == "search":
        return "search"

    if state["action"] == "summary":
        return "summary"

    if state["action"] == "followup":
        return "followup"

    return "log"


# -------------------------
# Build Graph
# -------------------------

workflow = StateGraph(CRMState)

workflow.add_node("detect", detect_intent)

workflow.add_node("log", log_node)

workflow.add_node("edit", edit_node)

workflow.add_node("search", search_node)

workflow.add_node("summary", summary_node)

workflow.add_node("followup", followup_node)

workflow.add_edge(START, "detect")

workflow.add_conditional_edges(
    "detect",
    route,
    {
        "log": "log",
        "edit": "edit",
        "search": "search",
        "summary": "summary",
        "followup": "followup",
    },
)

workflow.add_edge("log", END)
workflow.add_edge("edit", END)
workflow.add_edge("search", END)
workflow.add_edge("summary", END)
workflow.add_edge("followup", END)

graph = workflow.compile()


# -------------------------
# Entry Function
# -------------------------


def run(text: str):

    return graph.invoke(
        {
            "text": text,
            "action": "",
            "result": {},
        }
    )
