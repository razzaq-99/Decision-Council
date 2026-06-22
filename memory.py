"""
Persistent memory layer, backed by Pinecone.

This is what makes the council more than a one-off chatbot session:
every decision you bring it gets embedded and stored. When you bring a
new decision later -- in a different run, a different day -- the
council retrieves semantically similar past decisions and hands that
context to the personas, so the debate is informed by how you've
actually reasoned through things before.

Embeddings come from Voyage AI, which is the embeddings provider
Anthropic recommends since Claude itself doesn't expose an embeddings
endpoint. You'll need a (free-tier) Voyage API key alongside Pinecone.
"""

import os
import time
import uuid

from langchain_voyageai import VoyageAIEmbeddings
from pinecone import Pinecone, ServerlessSpec

INDEX_NAME = "decision-council"
EMBED_DIM = 1024  

_pc = None
_embedder = None


def _get_client() -> Pinecone:
    global _pc
    if _pc is None:
        _pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
    return _pc


def _get_embedder() -> VoyageAIEmbeddings:
    global _embedder
    if _embedder is None:
        
        _embedder = VoyageAIEmbeddings(model="voyage-3")
    return _embedder


def get_index():
    pc = _get_client()
    if not pc.has_index(INDEX_NAME):
        pc.create_index(
            name=INDEX_NAME,
            dimension=EMBED_DIM,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
        
        while not pc.describe_index(INDEX_NAME).status["ready"]:
            time.sleep(1)
    return pc.Index(INDEX_NAME)


def save_decision(decision: str, synthesis: str, persona_arguments: list) -> None:
    index = get_index()
    embedder = _get_embedder()
    vector = embedder.embed_query(decision)

    summary_lines = [f"{p['persona']}: {p['argument'][:200]}" for p in persona_arguments]

    index.upsert(
    vectors=[
        {
            "id": str(uuid.uuid4()),
            "values": vector,  
            "metadata": {
                "decision": decision,
                "synthesis": synthesis,
                "summary": "\n".join(summary_lines)
            }
        }
    ]
)


def find_similar_decisions(decision: str, top_k: int = 3, min_score: float = 0.75) -> list:
    index = get_index()
    embedder = _get_embedder()
    vector = embedder.embed_query(decision)

    results = index.query(vector=vector, top_k=top_k, include_metadata=True)

    memories = []
    for match in results.matches:
        if match.score < min_score:
            continue
        meta = match.metadata
        memories.append(
            f'Past decision: "{meta["decision"]}" -> how it resolved: {meta["synthesis"][:300]}'
        )
    return memories
