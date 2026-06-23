"""
Streamlit front-end.

Run with: streamlit run app.py
"""
import html
import random
from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from graph import build_graph

st.set_page_config(page_title="Decision Council", page_icon="⚖", layout="centered")

if "docket" not in st.session_state:
    st.session_state.docket = f"{random.randint(100, 999):03d}"

PERSONA_COLORS = {"Realist": "#7C93A8", "Skeptic": "#B5573A", "Optimist": "#8FA37E"}
PERSONA_ROLE = {
    "Realist": "grounded in fact",
    "Skeptic": "stress-tests the plan",
    "Optimist": "weighs the upside",
}

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500&display=swap');

:root {
    --ink: #13171D;
    --surface: #1B2027;
    --rule: #343C46;
    --text: #E9E6DC;
    --text-muted: #9CA3AD;
    --gold: #C9A24B;
}

html, body, [class*="css"] { font-family: 'IBM Plex Sans', sans-serif; }

.stApp { background: var(--ink); color: var(--text); }
#MainMenu, header, footer { visibility: hidden; }

.block-container { max-width: 760px; padding-top: 3rem; padding-bottom: 4rem; }

.eyebrow {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 0.4rem;
}

.masthead { border-bottom: 1px solid var(--rule); padding-bottom: 1.6rem; margin-bottom: 2.4rem; }

.docket {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    color: var(--text-muted);
    margin-bottom: 0.6rem;
}

.masthead h1 {
    font-family: 'Fraunces', serif;
    font-weight: 500;
    font-size: 2.6rem;
    line-height: 1.1;
    margin: 0 0 0.6rem 0;
    color: var(--text);
}

.masthead p { font-size: 0.95rem; color: var(--text-muted); max-width: 50ch; margin: 0; }

label, [data-testid="stWidgetLabel"] p {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase;
    color: var(--text-muted) !important;
}

.stTextArea textarea, [data-testid="stTextArea"] textarea {
    background: var(--surface) !important;
    border: 1px solid var(--rule) !important;
    border-radius: 4px !important;
    color: var(--text) !important;
    font-family: 'IBM Plex Sans', sans-serif !important;
    font-size: 0.98rem !important;
    padding: 1rem !important;
}
.stTextArea textarea:focus { border-color: var(--gold) !important; box-shadow: none !important; }

.stButton > button {
    background: var(--gold) !important;
    color: var(--ink) !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase;
    font-weight: 500 !important;
    padding: 0.7rem 1.6rem !important;
    transition: opacity 0.15s ease;
}
.stButton > button:hover { opacity: 0.85; color: var(--ink) !important; }
.stButton > button:disabled { background: var(--rule) !important; color: var(--text-muted) !important; }

.section-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin: 2.4rem 0 1rem 0;
    display: flex;
    align-items: center;
    gap: 0.8rem;
}
.section-label::after { content: ""; flex: 1; height: 1px; background: var(--rule); }

.persona-card {
    background: var(--surface);
    border: 1px solid var(--rule);
    border-radius: 4px;
    padding: 1.1rem 1.1rem 1.3rem 1.1rem;
    height: 100%;
}
.persona-role {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.66rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}
.persona-name {
    font-family: 'Fraunces', serif;
    font-size: 1.25rem;
    font-weight: 500;
    color: var(--text);
    margin-bottom: 0.7rem;
}
.persona-argument { font-size: 0.88rem; line-height: 1.55; color: var(--text); white-space: pre-wrap; }

.verdict-card {
    background: linear-gradient(180deg, rgba(201,162,75,0.08), rgba(201,162,75,0.02));
    border: 1px solid var(--gold);
    border-radius: 4px;
    padding: 1.6rem;
}
.verdict-text { font-size: 1rem; line-height: 1.65; color: var(--text); white-space: pre-wrap; }
.verdict-note { margin-top: 1rem; font-size: 0.78rem; color: var(--text-muted); font-style: italic; }

[data-testid="stExpander"] {
    background: var(--surface);
    border: 1px solid var(--rule) !important;
    border-radius: 4px;
}
[data-testid="stExpander"] summary {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--text-muted);
}
</style>
""",
    unsafe_allow_html=True,
)


def esc(text: str) -> str:
    return html.escape(text or "")


st.markdown(
    f"""
<div class="masthead">
    <div class="docket">CASE NO. {st.session_state.docket} &middot; ADVISORY PANEL</div>
    <h1>Decision Council</h1>
    <p>State the matter. Three advisors argue it from their own angle, briefed by
    a live search and any similar case already on file.</p>
</div>
""",
    unsafe_allow_html=True,
)

decision = st.text_area(
    "The matter before the council",
    placeholder="Should I take the new job offer, even though it means relocating?",
    height=110,
)

run = st.button("Convene the council", disabled=not decision.strip())

if run:
    graph = build_graph()
    with st.spinner("Briefing the panel..."):
        result = graph.invoke({"decision": decision})

    if result.get("relevant_memories"):
        with st.expander("Similar cases on file"):
            for m in result["relevant_memories"]:
                st.markdown(f'<div class="persona-argument" style="margin-bottom: 0.8rem;">{esc(m)}</div>', unsafe_allow_html=True)

    if result.get("research_notes"):
        with st.expander("Briefing notes from the field"):
            st.markdown(
                f'<div class="persona-argument">{esc(result["research_notes"])}</div>',
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-label">Opening arguments</div>', unsafe_allow_html=True)

    cols = st.columns(len(result["persona_arguments"]))
    for col, arg in zip(cols, result["persona_arguments"]):
        color = PERSONA_COLORS.get(arg["persona"], "#C9A24B")
        role = PERSONA_ROLE.get(arg["persona"], "")
        with col:
            st.markdown(
                f"""
                <div class="persona-card" style="border-top: 3px solid {color};">
                    <div class="persona-role" style="color: {color};">{esc(role)}</div>
                    <div class="persona-name">{esc(arg["persona"])}</div>
                    <div class="persona-argument">{esc(arg["argument"])}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="section-label">The council&rsquo;s finding</div>', unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="verdict-card">
            <div class="eyebrow">Synthesis</div>
            <div class="verdict-text">{esc(result["synthesis"])}</div>
            <div class="verdict-note">A thinking aid, not a directive — you make the call.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )