# Progress

**Current phase:** 1 — Engineering foundations (week 1 of 24)
**Current lesson:** 1.3 Data model and data structures
**Started:** 2026-12-12

## Waiting on you

- [ ] Lesson 1.3 exercise → [assignments/phase-01/03-data-structures/](assignments/phase-01/03-data-structures/README.md).
  Say "review 1.3" when done.
- [ ] Optional clean-up in 1.2: delete the 4 leftover `raise NotImplementedError` lines in `toolbox.py`

## Revision queue

Ask one at the start of each session. 1.1 was marked complete on 2026-12-26, once its core idea was shown (the grid check);
the remaining 1.1 items below are extra revision, not blockers.

- [x] Shared vs separate objects (A3 follow-up). Understood on 2026-12-26 after a step-by-step walk-through:
  predicted both `[[0] * 2 for _ in range(2)]` and `[[0] * 2] * 2` correctly after `[1][0] = 9`.
- [ ] 1.2 scope keywords: which keyword lets a function change a module-level name, and which an enclosing function's?
  (Answered `nonlocal` for a global name on 2026-12-26.)
- [ ] 1.1 Q1: would a shallow copy, `list(snapshot)`, in `restore` be enough? Which check fails, and why?
- [ ] 1.1 Q2: the total cost of deep-copying every checkpoint; the one-line `edit_last_message` change that makes shallow copies safe
- [ ] 1.1 Q3: what `add_message.__defaults__` shows for the buggy version, and what that means
- [ ] 1.1 interview: "Is Python pass-by-value or pass-by-reference?"
- [ ] 1.1 explanations: add the *why* to Bug 1 and Bug 3, and the cost half of Part C (one sentence each)
- [ ] Diagnostic Q9: corrected SQL query
- [ ] Diagnostic Q0: background (language and project where Postgres and JWT were used)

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
| 1.1 | Names, objects, references, mutability | **Complete** (2026-12-26) | Fixes 3/3; Part A 4/5; shared vs separate objects shown via grid check |
| 1.2 | Functions in depth | **Complete** (2026-12-26) | 9/9 checks after fixes; closures and late binding understood; `global` vs `nonlocal` mixed up |
| 1.3 | Data model and data structures | Taught, exercise assigned | — |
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

### 1.2 Functions in depth — review round 2 (2026-12-26): complete
- **Part B:** 9/9 after three rounds of fixes. The f-string error message needed step-by-step help.
- **Q1 (A2):** right that `count` is global and needs a declaration, but named `nonlocal` (a `SyntaxError` here) instead of `global`;
  didn't name `UnboundLocalError` or the "assignment makes it local" rule.
- **Interview (late binding):** correct: all three lambdas share one `i`, which is 2 after the loop. Fix (`lambda i=i: i`) not given; taught.
- **Revision from 1.1 (grid comprehension):** "don't know". Shared vs separate objects isn't solid yet; re-explained and kept in the revision queue.

### 1.2 Functions in depth — review round 1 (2026-12-26)
- **Part B:** 6/9.
  - `build_request`: joins rules with `"/n"` instead of `"\n"`. Passes the one-rule check by luck, since a single item needs no separator.
  - `call_tool`: an unknown tool raises `KeyError`, because only `TypeError` is caught. This also fails the stretch check, whose call list includes an unknown tool.
  - `run_calls`: correct when the budget runs out, but when every call fits, it falls through to the leftover
    `raise NotImplementedError`. The checks don't cover that path.
  - `make_budget`: correct, including independence between budgets.
  - Style: leftover `raise` lines after `return`, PEP 8 spacing, `i, j` / `lists` names,
    `range(len(...))` instead of iterating directly, building `messages` step by step instead of as a literal.
- **Part A:** A2, A3 (late binding) and A4 correct. In A1, line 2 is essentially right (it prints as `(2,)` with an int `4`);
  line 1 missed that empty `*args` and `**kwargs` still print, as `()` and `{}`.
- **Part C:** C1 is excellent: it spotted that a mislabelled tool bug sends the LLM into futile retries.
  C2 explains the mechanism correctly but not why keyword-only is *good*.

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
- **Paths the checks don't cover** (from 1.2): leftover stub lines, and cases no check exercises
  (`run_calls` with budget to spare). Trace every way out of a function, not only the tested ones.
- **Anticipating failures** (from 1.2): only the expected error (`TypeError`) was handled; the missing-key case crashed.
  Lesson 1.4 (exceptions) builds on this.
- **Shared vs separate objects** (1.1): needed three explanations; it clicked once broken into
  indexing → unrolled loop → comparison (2026-12-26). Keep asking small "how many objects exist?" questions.
  What worked: concrete step-by-step traces with a tiny check after each step, not one big diagram.
- **Scope keywords** (from 1.2): `global` for module-level names, `nonlocal` for an enclosing function's names.
- **Python syntax details** (from 1.2): f-strings and escape characters (`"\n"`) needed explicit help. Show exact syntax when introducing them.

## Session log

| Date | What happened |
|---|---|
| 2026-12-12 | Workspace set up (roadmap, tracking files). Lesson 1.1 taught. Diagnostic and 1.1 exercise assigned. |
| 2026-12-12 | 1.1 review round 1: fixes correct (3/3). Waiting on Part A run, review questions, diagnostic. |
| 2026-12-14 | Diagnostic reviewed. Phase 1 paced at 4–5 weeks. 1.1 still waiting on Part A run and review questions. |
| 2026-12-15 | Part A run by Claude on request (4/5). A3 explained on request; user short on time. Q1–Q3 and interview question still open. |
| 2026-12-15 | User chose to move on; 1.1 open items moved to the revision queue. Lesson 1.2 taught, exercise assigned. |
| 2026-12-26 | 1.2 review round 1: 6/9 checks, three bugs to fix, two questions open. |
| 2026-12-26 | 1.2 fixes reached 9/9; questions answered. **1.2 complete**, notes written. 1.3 unlocked. Grid revision still not understood. |
| 2026-12-26 | Grid re-taught step by step; both checks correct. **1.1 complete**, notes written. |
| 2026-12-26 | Lesson 1.3 taught (Big-O, hashing, data model); exercise assigned. Custom dunder methods moved to 1.5. |
