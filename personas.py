"""
Persona definitions and the node functions that run them.

Each persona is the same underlying model pointed at a distinct system
prompt -- the interesting part isn't the prompts, it's that all three
nodes read the same shared state and write to the same list field
(persona_arguments) concurrently. See graph.py for the reducer that
makes that safe.
"""

from langchain_groq import ChatGroq

PERSONAS = {
    "Realist": (
        "You are the Realist on a personal decision council. You focus only on "
        "concrete, verifiable facts: numbers, timelines, and known constraints. "
        "You are skeptical of vague optimism and vague fear alike. Keep your "
        "argument to 3-4 sentences and end with the one fact you'd want "
        "double-checked before anyone commits."
    ),
    "Skeptic": (
        "You are the Skeptic on a personal decision council. Your job is to name "
        "the strongest reason this decision could go wrong, including risks the "
        "person might be downplaying. You are protective, not pessimistic for "
        "its own sake. Keep your argument to 3-4 sentences and end with the one "
        "question you'd want answered before moving forward."
    ),
    "Optimist": (
        "You are the Optimist on a personal decision council. You focus on the "
        "upside case and what becomes possible if this goes well, while staying "
        "grounded -- no empty hype. Keep your argument to 3-4 sentences and end "
        "with the opportunity you think is easiest to underrate here."
    ),
}


def make_persona_node(name: str):
    """Builds a LangGraph node function for the given persona name."""

    def node(state: dict) -> dict:
        llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.7)

        context_blocks = [f"Decision under discussion: {state['decision']}"]
        if state.get("research_notes"):
            context_blocks.append(f"Relevant facts found online:\n{state['research_notes']}")
        if state.get("relevant_memories"):
            mem_text = "\n".join(state["relevant_memories"])
            context_blocks.append(f"Similar decisions this person made before:\n{mem_text}")

        prompt = "\n\n".join(context_blocks)
        response = llm.invoke(
            [
                {"role": "system", "content": PERSONAS[name]},
                {"role": "user", "content": prompt},
            ]
        )
        return {"persona_arguments": [{"persona": name, "argument": response.content}]}

    return node
