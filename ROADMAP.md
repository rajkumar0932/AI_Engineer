# Roadmap: Python Developer → AI Engineer → Agentic AI Engineer

24 weeks · 3–4 hours a day · Python assumed

**How to read this.** Phase 1 is planned lesson by lesson. Later phases list their topics and objectives in order.
Each is broken into lessons when we reach it, after checking current official documentation, so the APIs taught are the current stable ones.

## The learning architecture

```
Phase 1  Engineering foundations     wk 1–3    capstone: production-style backend
   │
Phase 2  LLM fundamentals            wk 4–6    capstone: LLM app with structured output, streaming, tools
   │
Phase 3  RAG engineering             wk 7–9    Project 1: Enterprise RAG Knowledge Assistant
   │
Phase 4  Agentic AI                  wk 10–14  Project 2: Autonomous Software Engineering Agent (to wk 15)
   │
Phase 5  Production AI engineering   wk 15–19  Project 3: Multi-Agent Financial Research Analyst (wk 15–17)
   │                                           Project 4: Production Customer Support Agent (wk 18–20)
Phase 6  Advanced specialization     wk 20–24  Project 5: Real-Time Voice Agent (wk 21–24)
```

Why this order: an agent is an LLM (Phase 2) that retrieves knowledge (Phase 3) and calls tools in a loop (Phase 4).
Every one of those runs inside a backend service (Phase 1) and must be measured, secured and deployed (Phase 5).
Skipping the foundations is how people end up able to demo an agent but not ship one.

## How every lesson works

```
concept + why → mechanism → working example → YOU build the exercise → review → questions → interview question → next lesson
```

A lesson counts as complete only when the exercise is reviewed and you can explain it, not when it has been explained to you.

---

## Phase 1 — Engineering foundations (weeks 1–3)

**Prerequisites:** Python syntax and basic programming.
**Outcome:** a production-style Python backend with a database, authentication, tests and Docker.

**Change (2026-12-26):** writing your own dunder methods moved from 1.3 to 1.5, because it needs classes,
which the diagnostic showed are new. 1.3 still covers which dunder method each built-in operation calls.

**Note on order.** Topics follow the sequence you chose. Tools you need before their own lesson
(a virtual environment, a git commit, a simple check script) are introduced just-in-time in a few minutes,
then taught properly in their own lesson.

| # | Lesson | You will be able to… |
|---|---|---|
| 0 | Diagnostic | Find what to move fast through and where to slow down |
| | **Advanced Python** | |
| 1.1 | Names, objects, references, mutability | Explain aliasing, mutable defaults, shallow vs deep copy; avoid shared-state bugs |
| 1.2 | Functions in depth | Use first-class functions, scope (LEGB), closures, `*args`/`**kwargs` |
| 1.3 | Data model and data structures | Know the Big-O of list/dict/set operations; explain hashing and hashability; know which dunder method each built-in operation calls |
| 1.4 | Exceptions and error handling | Design exception hierarchies; choose raise vs return; use `finally` and exception chaining |
| | **OOP and SOLID** | |
| 1.5 | Classes, dataclasses, composition | Choose dict vs dataclass vs class; write dunder methods (`__repr__`, `__eq__`, `__hash__`, `__len__`); prefer composition; use ABCs and Protocols |
| 1.6 | SOLID principles | Apply each principle in Python and spot violations in real code |
| | **Decorators and generators** | |
| 1.7 | Decorators | Write decorators with and without arguments, use `functools.wraps`; build retry and timing decorators |
| 1.8 | Iterators, generators, context managers | Stream large data with generators; write context managers |
| | **Asyncio and concurrency** | |
| 1.9 | Threads, processes, the GIL | Pick the right model for I/O-bound vs CPU-bound work |
| 1.10 | asyncio | Use `async`/`await`, `gather`, timeouts and semaphores to call many APIs concurrently |
| | **Type hints** | |
| 1.11 | Type hints and static checking | Annotate generics, `Optional`, `TypedDict`, Protocols; run a type checker |
| | **Pydantic** | |
| 1.12 | Pydantic | Validate and parse data; load settings from environment variables |
| | **HTTP and REST** | |
| 1.13 | HTTP, REST, JSON | Explain methods, status codes, headers and auth; call APIs with `httpx` |
| | **FastAPI** | |
| 1.14 | FastAPI basics | Build validated endpoints with automatic docs |
| 1.15 | FastAPI structure | Use routers, dependency injection, error handling and background tasks |
| | **PostgreSQL and SQL** | |
| 1.16 | SQL and schema design | Model data relationally; joins, aggregates, window functions |
| 1.17 | Indexes and transactions | Explain B-tree indexes, `EXPLAIN`, ACID and isolation; use Postgres from Python |
| | **Redis** | |
| 1.18 | Redis | Cache, rate-limit and queue work with Redis |
| | **Git and Linux** | |
| 1.19 | Git, Linux shell, environment variables | Branch, merge, rebase, open PRs; work in a shell; configure apps via the environment |
| | **Docker** | |
| 1.20 | Docker and Compose | Containerise an app; run app + Postgres + Redis together |
| | **Pytest** | |
| 1.21 | pytest | Use fixtures, parametrize and mocking; test an API |
| | **Authentication and authorization** | |
| 1.22 | Auth | Hash passwords; compare sessions and JWT; explain OAuth2; enforce role-based access |
| 1.C | **Phase 1 capstone** | Production-style backend: FastAPI + Postgres + Redis + auth + tests + Docker |

---

## Phase 2 — LLM fundamentals (weeks 4–6)

**Prerequisites:** Phase 1 (HTTP, async, Pydantic).
**Outcome:** an LLM-powered application with structured responses, streaming and external tools.

| Topic | You will be able to… |
|---|---|
| AI, ML, deep learning, generative AI | Place each on one map and say which kind of system you are building |
| Neural network fundamentals | Build and train a tiny network in NumPy; explain loss and gradient descent |
| Transformer architecture | Draw a decoder-only transformer and say what each block does |
| Attention mechanism | Compute scaled dot-product attention by hand and in NumPy |
| Tokenization | Explain BPE; count tokens; explain why tokens drive cost and limits |
| Embeddings | Compute cosine similarity by hand; explain what an embedding space captures |
| Context windows | Reason about what fits, what it costs, and where models lose information |
| LLM inference | Explain the next-token loop, prefill vs decode, and the KV cache |
| Sampling and temperature | Choose greedy, temperature or top-p for a task |
| Prompt engineering | Write and test system prompts and few-shot examples, measuring rather than guessing |
| Structured outputs | Get reliably parseable output validated by Pydantic |
| Function calling and tool calling | Define tool schemas and run the tool-call loop by hand |
| Streaming | Stream tokens from a model to a client |
| Model APIs and providers | Use the major model APIs and OpenAI-compatible endpoints; choose a model |
| Hallucinations, latency, cost | Explain why hallucinations happen; measure latency and token cost |
| Context engineering | Decide what goes into the context window, and in what order |
| **Phase 2 capstone** | LLM app with structured output, streaming and external tools |

---

## Phase 3 — RAG engineering (weeks 7–9)

**Prerequisites:** Phase 2 embeddings and tokenization; Phase 1 PostgreSQL.
**Outcome:** Project 1, the Enterprise RAG Knowledge Assistant.

| Topic | You will be able to… |
|---|---|
| Information retrieval | Build keyword search from scratch: inverted index, TF-IDF, BM25 |
| Document processing | Extract clean text and structure from PDF, DOCX, HTML and CSV |
| Chunking strategies | Compare fixed, recursive and structure-aware chunking; measure size and overlap |
| Embedding models | Choose a model using benchmarks, dimensions, cost and language |
| Vector databases | Explain why they exist and how ANN indexes (HNSW) trade recall for speed |
| Qdrant | Use collections, payloads, filters and search |
| pgvector | Store and search vectors inside Postgres; know when that is enough |
| Semantic search | Build dense retrieval end to end |
| Hybrid search | Combine BM25 and dense retrieval with reciprocal rank fusion |
| Reranking | Add a cross-encoder reranker and measure its latency/accuracy trade-off |
| Metadata filtering | Filter by department, date and access rights |
| Query rewriting | Use multi-query, HyDE and decomposition |
| Advanced RAG | Use contextual retrieval and parent-child chunks |
| Retrieval evaluation | Build a labelled set; compute recall@k, MRR, nDCG |
| RAGAS and custom metrics | Measure faithfulness, answer relevance, context precision and recall |
| Citations and grounding | Answer with sources and verify claims against retrieved text |

---

## Phase 4 — Agentic AI (weeks 10–14)

**Prerequisites:** Phase 2 tool calling; Phase 3 retrieval.
**Outcome:** Project 2, an agent that completes multi-step tasks with tools and persistent state.

| Topic | You will be able to… |
|---|---|
| What is an AI agent | Tell a workflow from an agent; know when you need one and when you don't |
| Agent loops | Build an agent loop from scratch, with no framework |
| ReAct | Implement reason → act → observe and read its traces |
| Planning and reasoning | Decompose tasks; compare plan-and-execute with ReAct |
| Tool calling and tool schemas | Design tools a model uses correctly: names, descriptions, arguments, errors |
| State management | Decide what the agent carries between steps and keep it consistent |
| Memory | Build short-term (conversation, summarisation) and long-term (stored, retrieved) memory |
| Reflection and retries | Add self-critique, error recovery, budgets and stopping conditions |
| Routing and parallel execution | Route work to the right path; run independent steps concurrently |
| Human-in-the-loop | Pause for approval before risky actions, then resume |
| LangChain | Explain the problems it solves and when to skip it |
| LangGraph | Build graphs with state, nodes and conditional edges |
| Checkpointing | Persist, resume and rewind agent state |
| Multi-agent systems | Use supervisors and handoffs; know when more agents hurt |
| MCP | Build an MCP server and client: tools, resources, prompts |
| Agent-to-agent communication | Connect agents built by different teams |

---

## Phase 5 — Production AI engineering (weeks 15–19)

**Prerequisites:** Phase 4.
**Outcome:** a deployed agentic system with monitoring, testing and security (Projects 3 and 4).

| Topic | You will be able to… |
|---|---|
| Evaluation datasets | Build test sets that reflect real use, including failure cases |
| Agent and trajectory evaluation | Score tool choice, arguments, permissions, recovery and task completion, not just the final answer |
| LLM-as-a-judge | Use a model to grade outputs, and check the judge itself |
| Tracing and observability | Trace every model and tool call; use Langfuse |
| Prompt injection | Attack your own system and defend it |
| Security and guardrails | Validate inputs and outputs below the prompt |
| Tool permission systems | Enforce who may call which tool with which arguments |
| Rate limiting, caching, retries | Protect providers and users; retry with backoff |
| Background jobs | Run long tasks outside the request with Redis-backed queues |
| Model routing | Send each request to the cheapest model that handles it |
| Cost and latency optimization | Measure and reduce tokens, calls and wait time |
| Docker and AWS deployment | Deploy the system to the cloud |
| CI/CD | Run tests and evals on every change |
| Production monitoring | Alert on errors, cost spikes and quality drops |

---

## Phase 6 — Advanced specialization (weeks 20–24)

**Prerequisites:** Phase 2 fundamentals; Phase 5 for deployment.
**Outcome:** Project 5 and a clear grasp of the engineering trade-offs underneath AI products.

| Topic | You will be able to… |
|---|---|
| Hugging Face and open-source LLMs | Find, run and compare open models |
| PyTorch fundamentals | Read and modify model code |
| Fine-tuning, LoRA and QLoRA | Explain when fine-tuning beats prompting and RAG; run a LoRA fine-tune |
| Model serving and inference optimization | Serve a model; use quantization and batching |
| Multimodal AI | Work with image, audio and text together |
| Voice agents | Build speech-to-text → agent → text-to-speech with turn-taking |
| Browser agents and sandboxed execution | Let agents act safely in browsers and sandboxes |
| Distributed workflows and advanced architectures | Run durable, distributed agent workflows |
| Research paper implementation | Reproduce a recent AI engineering paper |

---

## What we deliberately don't spend time on early

- Training an LLM from scratch.
- Deep mathematical derivations of every transformer component.
- Learning five competing agent frameworks (learn LangGraph deeply, and the architecture underneath it).
- Basic chatbot clones.
- Fine-tuning before understanding RAG and inference.
- Multi-agent systems before a single agent works well.
- Letting Claude Code write the projects.
