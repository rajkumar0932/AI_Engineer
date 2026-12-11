# Projects

Three deeply engineered projects beat ten shallow ones. **Priority order if time runs short:**
Project 2 (software engineering agent) → Project 1 (enterprise RAG) → Project 4 (support agent).

Each project is built incrementally, only after the concepts it needs have been learned.

## Engineering checklist (every project)

| Component | What must be demonstrated |
|---|---|
| Architecture | System architecture diagram |
| Backend | Modular, maintainable APIs |
| Database | Proper schema and indexing |
| Agent | Real tool execution and state (where applicable) |
| Evaluation | At least 30–50 test cases and a benchmark |
| Reliability | Retries, timeouts, error handling |
| Security | Authentication, authorization, prompt-injection defence |
| Observability | Traces, logs, metrics |
| Deployment | Docker configuration, environment config, cloud deployment |
| Testing | Unit and integration tests |
| Documentation | README, setup, API docs |

A correct final answer doesn't make a good agent. Also measure: did it pick the right tool, pass the right arguments,
respect permissions, recover from errors and finish the task?

---

## Project 1 — Enterprise RAG Knowledge Assistant

**When:** weeks 7–9 · **Level:** intermediate · **Status:** not started

Answers questions over thousands of enterprise documents.

Features: PDF, DOCX, CSV and web ingestion · semantic and hybrid search · reranking and contextual retrieval ·
source citations · access control by user and department · query rewriting · retrieval-quality evaluation ·
document updates and deletion.

Tech: FastAPI, PostgreSQL, Qdrant, embeddings, reranking, Redis.

**Standout benchmark:** basic vector search vs hybrid search vs hybrid + reranking: retrieval accuracy, latency, cost.

Evaluation results: _none yet_

---

## Project 2 — Autonomous Software Engineering Agent

**When:** weeks 10–15 · **Level:** advanced · **Priority:** highest · **Status:** not started

Takes a GitHub issue, explores the repository, proposes a fix, edits code, runs tests and opens a pull request.

Features: GitHub integration · repository understanding · issue decomposition · code search and retrieval ·
file editing · sandboxed test execution · error analysis and retries · human approval before committing ·
pull request generation · agent evaluation.

Tech: Python, LangGraph, MCP, GitHub API, Docker, FastAPI.

**Standout benchmark:** 30–50 real repository tasks: task completion, test pass rate, token cost, execution time.

Evaluation results: _none yet_

---

## Project 3 — Multi-Agent Financial Research Analyst

**When:** weeks 15–17 · **Level:** advanced · **Status:** not started

Investigates public company information and produces a sourced research report.

Agents: researcher · financial analyst · news analyst · skeptic (challenges unsupported claims) · report writer.

Features: multiple data sources · tool calling · parallel execution · evidence tracking ·
conflicting-source detection · human approval · citation-backed reports.

Tech: LangGraph, Python, MCP, FastAPI, PostgreSQL.

**Standout benchmark:** single-agent vs multi-agent on accuracy, cost and latency. More agents shouldn't automatically win.

Evaluation results: _none yet_

---

## Project 4 — Production Customer Support Agent

**When:** weeks 18–20 · **Level:** advanced, production-focused · **Status:** not started

Understands tickets, retrieves customer information and takes authorized actions.

Features: customer database integration · order lookup · refund eligibility checking · ticket classification ·
email drafting · human approval for sensitive actions · audit logs · role-based permissions.

Tech: FastAPI, LangGraph, MCP, PostgreSQL, Redis, Langfuse.

**Standout benchmark:** prompt-injection resistance, permission enforcement, complete audit trails.

Evaluation results: _none yet_

---

## Project 5 — Real-Time Voice Agent

**When:** weeks 21–24 · **Level:** advanced specialization · **Status:** not started

A voice assistant that converses, retrieves information and executes tasks.

Features: speech-to-text · text-to-speech · streaming responses · conversation memory · tool calling ·
interruptions and turn-taking · latency monitoring.

Tech: Python, real-time model APIs, FastAPI, WebSockets, Redis.

**Standout benchmark:** end-to-end response latency and interruption handling.

Evaluation results: _none yet_
