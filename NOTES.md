# Notes

Concise notes and interview answers. A lesson's notes are added once the lesson is **completed**
(exercise reviewed and understood), not when it is merely explained.

Format for each lesson: key ideas · one diagram or example · pitfalls · interview Q&A.

## Phase 1 — Engineering foundations

### 1.1 Names, objects, references and mutability (completed 2026-12-26)

**Key ideas**
- A variable is a name tag pointing at an object, not a box holding a value. `b = a` copies nothing:
  it adds a second name for the same object.
- `a is b` asks "same object?"; `a == b` asks "same value?".
- Mutable objects (list, dict, set) change in place; immutable ones (int, str, tuple) never do,
  so every "change" to them creates a new object.
- **Mutate vs rebind:** `b.append(3)` changes the shared object; `b = [9]` only moves the name `b`.
- Functions receive references to the caller's objects: mutating an argument is visible to the caller, rebinding it isn't.
- **The question to ask every time: how many objects actually exist?**

**Example: one row or three?**
```python
a = [[0] * 2 for _ in range(2)]   # the comprehension makes a NEW row each time → 2 rows
a[1][0] = 9                       # [[0, 0], [9, 0]]

b = [[0] * 2] * 2                 # one row, put in twice → 1 row
b[1][0] = 9                       # [[9, 0], [9, 0]]
```
`[0] * 2` is safe because ints are immutable: sharing an object only causes trouble when it can be mutated.

**Pitfalls met**
- **Mutable default argument:** `def f(history=[])` creates the list once, when `def` runs, so every call shares it.
  In a chat server that's a data leak between users. Fix: `history=None`, then `if history is None: history = []`.
- **Shallow copy:** `lst.copy()` or `list(lst)` makes a new outer list, but the objects inside are still shared.
  `copy.deepcopy` copies all the way down, at a cost proportional to the whole structure.
- **Assignment isn't a copy:** `store[user] = snapshot` makes the store and the snapshot the same list.
- `a = a + [4]` builds a new list (rebind); `a += [4]` extends the same list (mutate).

**Interview Q&A**
- *What's wrong with `def f(x=[])`?* The default is evaluated once at definition time and shared by every call
  that omits `x`. Use `None` as the default and create the list inside.
- *Shallow vs deep copy?* A shallow copy duplicates only the container; a deep copy duplicates everything inside too.
  Prefer not mutating shared state at all (build new objects), which is what agent frameworks do with state.

### 1.2 Functions in depth (completed 2026-12-26)

**Key ideas**
- Functions are objects. `tools = {"add": add}` stores the function itself; `tools["add"](2, 3)` looks it up and calls it.
  Without `()` it's the function; with `()` it's a call.
- `def f(a, *args, b=0, **kwargs)`: `a` is positional; `*args` collects extra positional arguments into a tuple;
  `b` comes after `*args`, so it's keyword-only; `**kwargs` collects extra keyword arguments into a dict.
  When nothing lands in them they still exist, as `()` and `{}`.
- In a call, `*` and `**` unpack: `f(*[1, 2])` is `f(1, 2)`, and `f(**{"a": 1})` is `f(a=1)`.
- Name lookup is LEGB: Local → Enclosing → Global → Built-in.
  Assigning to a name anywhere in a function makes it local for the whole function, so reading it first raises `UnboundLocalError`.
  Use `global` to change a module-level name, and `nonlocal` to change an enclosing function's name.
- A closure remembers *variables, not values*: it looks them up when it runs.

**The agent pattern from the exercise**
- To run a tool the LLM asked for: check `name in registry`, then call `registry[name](**arguments)`.
- Turn failures into error results (`{"ok": False, "error": ...}`) instead of crashing: the LLM reads them and can try again.
- Check the name with `in` rather than catching `KeyError`, which would mislabel a `KeyError` raised inside a tool.
- `inspect.signature(fn).bind(**arguments)` checks the arguments without running the tool,
  so a `TypeError` after that is a bug inside the tool, not bad arguments.
- Write error messages for the reader who must fix the problem: `f"unknown tool: {name}"`, not `"key error"`.
- A budget closure (`make_budget`) stops an agent from looping forever.

**Pitfalls met**
- `"/n"` is not a newline; `"\n"` is. A test with one item can't catch a separator bug.
- Leftover code after a loop *can* run: `run_calls` crashed when the budget never ran out. Check every way out of a function.

**Interview Q&A**
- *What is a closure?* An inner function that keeps access to the variables of the function it was created in,
  even after that function has returned. Each call to the outer function creates fresh variables (independent budgets).
- *Why does `[lambda: i for i in range(3)]` give `[2, 2, 2]`?* All three lambdas refer to the same variable `i`,
  looked up when they're called; after the loop, `i` is 2. Fix: `lambda i=i: i`, because a default is evaluated
  once, when the lambda is created (the same rule as the mutable-default bug in 1.1).
- *Why does `count += 1` raise `UnboundLocalError` when `count` is global?* The assignment makes `count` local to the function,
  and it's read before it has a local value. Declare `global count` (not `nonlocal`, which is only for enclosing functions).

## Phase 2 — LLM fundamentals

_Nothing yet._

## Phase 3 — RAG engineering

_Nothing yet._

## Phase 4 — Agentic AI

_Nothing yet._

## Phase 5 — Production AI engineering

_Nothing yet._

## Phase 6 — Advanced specialization

_Nothing yet._

## Architecture decisions

Decisions made in projects, each with the reason and the trade-off.

_Nothing yet._

## Interview question bank

Questions met in lessons and reviews, with my own answers.

_Nothing yet._
