"""
The Decision Council graph.

Shape of it:

        START
       /     \\
 retrieve_memory   research          <- run in parallel, both feed every persona
       \\     /
   persona_realist  persona_skeptic  persona_optimist   <- fan-out, run in parallel
       \\__________________|__________________/
                      synthesize                        <- fan-in, waits for all three
                           |
                      save_memory
                           |
                          END

`persona_arguments` uses an `operator.add` reducer because three nodes
write to it in the same superstep -- without the reducer, LangGraph
would have no way to merge three concurrent writes to one field.

This graph doesn't need a checkpointer: unlike a long-running approval
agent, it's a single synchronous pass with no pause point. If you later
want to let a user edit a persona's argument mid-debate before
synthesis, that's exactly the kind of thing an `interrupt()` node
would be good for.
"""

import operator
from typing import Annotated, Optional, TypedDict

from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph

from memory import find_similar_decisions, save_decision
from personas import PERSONAS, make_persona_node
from research import research_topic


class CouncilState(TypedDict):
    decision: str
    research_notes: Optional[str]
    relevant_memories: Optional[list]
    persona_arguments: Annotated[list, operator.add]
    synthesis: Optional[str]


def retrieve_memory(state: CouncilState) -> dict:
    return {"relevant_memories": find_similar_decisions(state["decision"])}


def research(state: CouncilState) -> dict:
    return {"research_notes": research_topic(state["decision"])}


def synthesize(state: CouncilState) -> dict:
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)

    arguments_text = "\n\n".join(
        f"{a['persona']}:\n{a['argument']}" for a in state["persona_arguments"]
    )

    prompt = (
        f"Decision: {state['decision']}\n\n"
        f"Here is what each member of the council argued:\n\n{arguments_text}\n\n"
        "Write a balanced synthesis in 4-6 sentences. Don't just average the "
        "opinions -- name the real tension between them, and end with one "
        "concrete next step the person could take to reduce their biggest "
        "uncertainty. This is a thinking aid, not a directive; the person "
        "makes the final call."
    )
    response = llm.invoke(prompt)
    return {"synthesis": response.content}


def save_memory(state: CouncilState) -> dict:
    save_decision(state["decision"], state["synthesis"], state["persona_arguments"])
    return {}


def build_graph():
    graph = StateGraph(CouncilState)

    graph.add_node("retrieve_memory", retrieve_memory)
    graph.add_node("research", research)
    for name in PERSONAS:
        graph.add_node(f"persona_{name.lower()}", make_persona_node(name))
    graph.add_node("synthesize", synthesize)
    graph.add_node("save_memory", save_memory)

    
    graph.add_edge(START, "retrieve_memory")
    graph.add_edge(START, "research")

    
    for name in PERSONAS:
        graph.add_edge("retrieve_memory", f"persona_{name.lower()}")
        graph.add_edge("research", f"persona_{name.lower()}")

    
    for name in PERSONAS:
        graph.add_edge(f"persona_{name.lower()}", "synthesize")

    graph.add_edge("synthesize", "save_memory")
    graph.add_edge("save_memory", END)

    return graph.compile()
