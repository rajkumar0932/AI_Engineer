# Progress

**Current phase:** 1 — Engineering foundations (week 1 of 24)
**Current lesson:** 1.1 Names, objects, references and mutability
**Started:** 2026-12-12

## Waiting on you

- [ ] Diagnostic → [assignments/phase-01/00-diagnostic.md](assignments/phase-01/00-diagnostic.md) (still blank; needed before 1.2)
- [x] Lesson 1.1 Part B fixes (3/3 checks pass)
- [ ] Lesson 1.1 Part A: run the five snippets, fill in "Actual output", explain A3
- [ ] Lesson 1.1 review questions Q1–Q3 and the interview question (reply in chat)

When these are done, 1.1 can be marked complete and 1.2 unlocked.

## Phases

| Phase | Weeks | Status |
|---|---|---|
| 1 Engineering foundations | 1–3 | In progress |
| 2 LLM fundamentals | 4–6 | Not started |
| 3 RAG engineering | 7–9 | Not started |
| 4 Agentic AI | 10–14 | Not started |
| 5 Production AI engineering | 15–19 | Not started |
| 6 Advanced specialization | 20–24 | Not started |

## Phase 1 lessons

Status values: not started · taught, exercise assigned · in review · **complete** (implemented and understood).

| # | Lesson | Status | Result |
|---|---|---|---|
| 0 | Diagnostic | Assigned, not started | — |
| 1.1 | Names, objects, references, mutability | In review | Fixes 3/3; Part A 4/5 predicted (A3 missed, not yet run) |
| 1.2 | Functions in depth | Not started | — |
| 1.3 | Data model and data structures | Not started | — |
| 1.4 | Exceptions and error handling | Not started | — |
| 1.5 | Classes, dataclasses, composition | Not started | — |
| 1.6 | SOLID principles | Not started | — |
| 1.7 | Decorators | Not started | — |
| 1.8 | Iterators, generators, context managers | Not started | — |
| 1.9 | Threads, processes, the GIL | Not started | — |
| 1.10 | asyncio | Not started | — |
| 1.11 | Type hints and static checking | Not started | — |
| 1.12 | Pydantic | Not started | — |
| 1.13 | HTTP, REST, JSON | Not started | — |
| 1.14 | FastAPI basics | Not started | — |
| 1.15 | FastAPI structure | Not started | — |
| 1.16 | SQL and schema design | Not started | — |
| 1.17 | Indexes and transactions | Not started | — |
| 1.18 | Redis | Not started | — |
| 1.19 | Git, Linux shell, environment variables | Not started | — |
| 1.20 | Docker and Compose | Not started | — |
| 1.21 | pytest | Not started | — |
| 1.22 | Authentication and authorization | Not started | — |
| 1.C | Phase 1 capstone | Not started | — |

## Assignment results

### 1.1 Names, objects, mutability — review round 1 (2026-12-12)
- **Part B code:** all 3 bugs fixed with minimal changes (`None` default, `deepcopy` in `checkpoint` and `restore`). 3/3 checks pass.
  Nits: PEP 8 spacing (`history= []`), the `None` check sits outside the new-user branch, and the docstring has a stray whitespace line.
- **Part A:** predictions A1, A2, A4, A5 correct; A3 wrong (predicted one row changes). Snippets not yet run; A3 not yet explained.
- **Explanations:** Bug 2 explained precisely. Bugs 1 and 3 identify *what* but not the mechanism:
  Bug 1 doesn't say the default is created once, at `def` time; Bug 3 doesn't say assignment makes the store and the snapshot the same object.
- **Part C:** aliasing of the caller's list identified correctly; the cost of copying wasn't addressed.
- **Not yet shown:** why `restore` needs a deep (not shallow) copy; the cost of deep-copying every checkpoint.

## Weak areas

- **Explaining the mechanism precisely** (from 1.1): say *when* and *why* something happens, not only *what*.
  Use Python's terms (`None`, list, object, name), not null, array or box.

## Session log

| Date | What happened |
|---|---|
| 2026-12-12 | Workspace set up (roadmap, tracking files). Lesson 1.1 taught. Diagnostic and 1.1 exercise assigned. |
| 2026-12-12 | 1.1 review round 1: fixes correct (3/3). Waiting on Part A run, review questions, diagnostic. |
