# Decision Council

A multi-agent AI decision-making assistant that helps users think through complex personal, career, and life decisions using collaborative reasoning, live web research, and long-term semantic memory.

Instead of generating a single answer, Decision Council convenes a council of AI advisors that analyze your decision from different perspectives, challenge assumptions, identify risks, and explore opportunities before producing a final synthesis.

Built with LangGraph, Claude Sonnet, Pinecone, Voyage AI, and Streamlit.

---

## Overview

Decision Council combines:

* Live web research
* Long-term semantic memory
* Parallel AI reasoning
* Human-in-the-loop feedback
* Structured decision synthesis

to create an intelligent decision-support system that becomes more useful over time.

When you submit a decision, the system researches relevant information, recalls similar past decisions, launches multiple advisor personas, gathers your feedback, and produces a final recommendation grounded in both context and reasoning.

---

## Key Features

### Live Research

Automatically gathers relevant information from the web to provide current context before generating recommendations.

### Long-Term Memory

Stores previous decisions in Pinecone and retrieves semantically similar cases using vector search.

### Multi-Agent Reasoning

Three specialized advisors analyze every decision:

| Persona  | Responsibility                                                     |
| -------- | ------------------------------------------------------------------ |
| Realist  | Evaluates facts, constraints, and practical considerations         |
| Skeptic  | Identifies risks, assumptions, and blind spots                     |
| Optimist | Explores opportunities, upside potential, and future possibilities |

### Human-in-the-Loop Interaction

Review advisor opinions and provide feedback before the final synthesis is generated.

### Intelligent Synthesis

Rather than averaging opinions, the system identifies the core tension between viewpoints and recommends actionable next steps.

### Persistent Learning

Every completed decision becomes part of the memory layer and can be recalled in future sessions.

---

## How It Works

1. User submits a decision.
2. The system performs web research.
3. Similar historical decisions are retrieved from memory.
4. Three advisor personas run in parallel.
5. User feedback is collected.
6. A synthesis is generated.
7. The decision is stored for future retrieval.

---

## Architecture

```text
                          START
                             |
             +---------------+---------------+
             |                               |
             v                               v
      Retrieve Memory                Web Research
             |                               |
             +---------------+---------------+
                             |
                             v
         +---------------------------------------+
         |      Parallel Advisor Generation      |
         +---------------------------------------+
                |         |           |
                v         v           v
            Realist    Skeptic    Optimist
                |         |           |
                +---------+-----------+
                          |
                          v
                  User Feedback
                    (Interrupt)
                          |
                          v
                    Synthesis
                          |
                          v
                    Save Memory
                          |
                          v
                         END
```

---

## Technology Stack

| Layer               | Technology             |
| ------------------- | ---------------------- |
| Agent Orchestration | LangGraph              |
| LLM                 | Claude Sonnet          |
| Vector Database     | Pinecone               |
| Embeddings          | Voyage AI (`voyage-3`) |
| Web Search          | DuckDuckGo (`ddgs`)    |
| Frontend            | Streamlit              |

---

## Project Structure

```text
decision-council/
│
├── app.py
├── graph.py
├── personas.py
├── memory.py
├── research.py
├── requirements.txt
├── .env.example
└── README.md
```

### File Descriptions

| File               | Description                              |
| ------------------ | ---------------------------------------- |
| `app.py`           | Streamlit application and user interface |
| `graph.py`         | LangGraph workflow orchestration         |
| `personas.py`      | Advisor persona definitions              |
| `memory.py`        | Pinecone memory storage and retrieval    |
| `research.py`      | Web research functionality               |
| `requirements.txt` | Project dependencies                     |

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd decision-council
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Add your API keys:

```env
ANTHROPIC_API_KEY=your_anthropic_key
PINECONE_API_KEY=your_pinecone_key
VOYAGE_API_KEY=your_voyage_key
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

The Pinecone index will be created automatically during the first run.

---

## Usage

### Typical Workflow

1. Enter a decision or dilemma.
2. Click **Convene the Council**.
3. Wait for research and advisor analysis.
4. Review the arguments from each advisor.
5. Optionally provide feedback or challenge assumptions.
6. Receive the final synthesis and recommended next step.

---

## Example Questions

* Should I leave my current job for a startup?
* Is pursuing a master's degree worth it?
* Should I relocate for a career opportunity?
* Is this business idea worth pursuing?
* Should I accept a lower salary in exchange for equity?

---

## Semantic Memory Demonstration

Decision Council uses semantic retrieval rather than keyword matching.

Example:

**Decision 1**

> Should I take a lower salary to join an early-stage startup for equity?

Later:

**Decision 2**

> A startup offered me a founding engineer role with below-market compensation. Is the equity worth it?

Even though the wording differs, the first decision can be retrieved because both share similar meaning.

---

## Future Enhancements

* Multi-user support
* User-specific memory namespaces
* Decision outcome tracking
* Confidence scoring
* Advanced research integrations
* Analytics dashboard
* Voice interactions
* Personalized advisor personas

---

## Limitations

* Not financial, legal, or medical advice.
* Web search quality depends on available sources.
* Memory currently grows without automatic pruning.
* Public deployments require user-level memory isolation.

---

## Disclaimer

Decision Council is designed as a decision-support tool. It helps users evaluate options, identify trade-offs, and reduce uncertainty, but it does not make decisions on behalf of users.

Users remain fully responsible for any decisions they make based on the information generated by the system.
