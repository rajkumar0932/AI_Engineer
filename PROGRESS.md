# Progress

**Current phase:** 1 — Engineering foundations (week 1 of 24)
**Current lesson:** 1.1 Names, objects, references and mutability
**Started:** 2026-12-12

## Waiting on you

- [x] Diagnostic (2026-12-14). Background question still blank: which languages and projects used Postgres and JWT?
- [x] Lesson 1.1 Part B fixes (3/3 checks pass)
- [x] Lesson 1.1 Part A run (Claude ran it on request, 2026-12-15): 4/5 correct
- [x] Lesson 1.1 A3: explained by Claude on request (2026-12-15). Revision check for next session:
  predict `grid = [[0] * 3 for _ in range(3)]; grid[1][2] = 5; print(grid)` without running it.
- [ ] Lesson 1.1 review questions Q1–Q3 and the interview question (reply in chat)
- [ ] Small: fix the two bugs in diagnostic Q9 (SQL) and send the corrected query

When these are done, 1.1 can be marked complete and 1.2 unlocked.

## Pace (set from the diagnostic, 2026-12-14)

Lesson order is unchanged. Expected Phase 1 length: **4–5 weeks instead of 3**, because most of "Advanced Python" is new.

- **Full pace (new to you):** 1.2–1.12 (functions, `*args`, classes, decorators, generators, context managers,
  concurrency, asyncio, type hints, Pydantic), 1.14–1.15 FastAPI, 1.19 Git/Linux, 1.20 Docker, 1.21 pytest.
- **Faster (fill the gaps, then exercise):** 1.13 HTTP, 1.16–1.17 SQL, 1.18 Redis, 1.22 auth.
- **Tooling that has to arrive just-in-time:** virtual environment and pip (rated 0), needed at 1.12.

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
| 0 | Diagnostic | **Complete** | 2 of 10 knowledge questions solid (comprehensions, 401/403); SQL and REST partly right; 7 unknown |
| 1.1 | Names, objects, references, mutability | In review | Fixes 3/3; Part A 4/5 (A3 missed, explanation pending) |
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

### 0 Diagnostic (2026-12-14)

| Q | Topic | Result |
|---|---|---|
| 0 | Background | Blank |
| 1 | Comprehensions | Correct |
| 2 | `*args` / `**kwargs` | Don't know |
| 3 | Decorators | Don't know |
| 4 | Generators | Don't know |
| 5 | Class attributes | Don't know (same shared-mutable bug as 1.1 Bug 1, via a class) |
| 6 | Context managers | Don't know |
| 7 | Concurrency / asyncio | Don't know |
| 8 | Type hints / Pydantic | Don't know |
| 9 | SQL | Right shape (JOIN, SUM, GROUP BY, HAVING). Two bugs: joins `customers.id = orders.id` instead of `orders.customer_id` (silently wrong rows); `HAVING … DESC` is a syntax error, needs `ORDER BY … DESC` |
| 10 | HTTP | 401 vs 403 correct. GET/POST described as database operations rather than HTTP semantics (safe/idempotent vs creating). REST partly right |
| 11 | Self-rating | venv/pip 0, Git 1, Linux 0, asyncio 0, Docker 1, pytest 0, web frameworks 0, Postgres/MySQL 2, Redis 1, JWT/OAuth 2 |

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
- **Intermediate Python features** (from diagnostic): `*args`/`**kwargs`, decorators, generators, classes,
  context managers, asyncio, type hints. All new; they're taught at full pace in 1.2–1.11.
- **SQL join correctness** (from diagnostic): joining on the wrong key gives silently wrong results.
  Always check which column is the foreign key.
- **HTTP semantics vs storage** (from diagnostic): GET/POST describe what a request means, not what the database does.

## Session log

| Date | What happened |
|---|---|
| 2026-12-12 | Workspace set up (roadmap, tracking files). Lesson 1.1 taught. Diagnostic and 1.1 exercise assigned. |
| 2026-12-12 | 1.1 review round 1: fixes correct (3/3). Waiting on Part A run, review questions, diagnostic. |
| 2026-12-14 | Diagnostic reviewed. Phase 1 paced at 4–5 weeks. 1.1 still waiting on Part A run and review questions. |
| 2026-12-15 | Part A run by Claude on request (4/5). A3 explained on request; user short on time. Q1–Q3 and interview question still open. |
