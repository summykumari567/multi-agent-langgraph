from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from openai import OpenAI

# -----------------------------
# 1. OpenAI Client
# -----------------------------
client = OpenAI(api_key="YOUR_API_KEY")

# -----------------------------
# 2. State Definition
# -----------------------------
class ResearchState(TypedDict):
    topic: str
    plan: str
    sources: List[str]
    summary: str
    critique: dict
    final_report: str
    revision_count: int

# -----------------------------
# 3. Agents
# -----------------------------
def planner(state: ResearchState):
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": f"Create a research plan for: {state['topic']}"
        }]
    )
    state["plan"] = resp.choices[0].message.content
    return state


def searcher(state: ResearchState):
    # Dummy sources (replace with real search API)
    state["sources"] = [
        f"Source about {state['topic']} - 1",
        f"Source about {state['topic']} - 2"
    ]
    return state


def summarizer(state: ResearchState):
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": f"Summarize these sources:\n{state['sources']}"
        }]
    )
    state["summary"] = resp.choices[0].message.content
    return state


def critic(state: ResearchState):
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": f"Critique this summary and give score (0-1):\n{state['summary']}\nReturn JSON {{score: float}}"
        }]
    )

    try:
        import json
        state["critique"] = json.loads(resp.choices[0].message.content)
    except:
        state["critique"] = {"score": 0.5}

    state["revision_count"] += 1
    return state


def writer(state: ResearchState):
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": f"Write final report on:\n{state['summary']}"
        }]
    )
    state["final_report"] = resp.choices[0].message.content
    return state

# -----------------------------
# 4. Condition (Revision Loop)
# -----------------------------
def should_continue(state: ResearchState):
    score = state["critique"].get("score", 0)

    if score < 0.8 and state["revision_count"] < 3:
        return "summarizer"
    return "writer"

# -----------------------------
# 5. Build Graph
# -----------------------------
builder = StateGraph(ResearchState)

builder.add_node("planner", planner)
builder.add_node("searcher", searcher)
builder.add_node("summarizer", summarizer)
builder.add_node("critic", critic)
builder.add_node("writer", writer)

builder.set_entry_point("planner")

builder.add_edge("planner", "searcher")
builder.add_edge("searcher", "summarizer")
builder.add_edge("summarizer", "critic")

builder.add_conditional_edges(
    "critic",
    should_continue,
    {
        "summarizer": "summarizer",
        "writer": "writer"
    }
)

builder.add_edge("writer", END)

graph = builder.compile()

# -----------------------------
# 6. Run
# -----------------------------
if __name__ == "__main__":
    result = graph.invoke({
        "topic": "Artificial Intelligence in Healthcare",
        "plan": "",
        "sources": [],
        "summary": "",
        "critique": {},
        "final_report": "",
        "revision_count": 0
    })

    print("\n📄 Final Report:\n")
    print(result["final_report"])