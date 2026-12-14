# Lesson 1.2 exercise — functions in depth

**Time:** about 1 hour · **Needs:** Python only, no packages · **Write your answers in** [answers.md](answers.md)

The key ideas from the lesson:
1. Functions are objects. You can store them in dicts, pass them and return them. `f` is the function; `f()` calls it.
2. In a definition, `*args` collects extra positional arguments into a **tuple**, and `**kwargs` collects extra keyword
   arguments into a **dict**. Parameters after `*args` are **keyword-only**.
3. In a call, `*` and `**` unpack: `f(*[1, 2])` means `f(1, 2)`, and `f(**{"a": 1})` means `f(a=1)`.
4. Name lookup follows LEGB: Local, Enclosing, Global, Built-in. If a function assigns to a name anywhere in its body,
   that name is local for the whole function, unless it is declared `nonlocal` or `global`.
5. A closure remembers the *variables* of the function it was created in, not their values at that moment.

---

## Part A — Predict (10 min)

Write your predictions in `answers.md`. Running them afterwards is recommended (save as `try.py`, run `python try.py`).
If you're short on time, just predict, and I'll check them in the review.

```python
# A1
def f(a, *args, b=0, **kwargs):
    print(a, args, b, kwargs)

f(1, b=2)
f(*[1, 2], **{"b": 3, "c": 4})
```

```python
# A2
count = 0

def increment():
    count += 1

increment()
print(count)
```

```python
# A3
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])
```

```python
# A4
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

a = make_counter()
b = make_counter()
a()
a()
print(a(), b())
```

---

## Part B — Build an agent's toolbox (45 min)

[toolbox.py](toolbox.py) is the part of an agent that turns an LLM's tool request into a real function call.
Fill in the TODO functions in order:

| Function | What it practises |
|---|---|
| `build_request` | `*args`, keyword-only parameters, `**kwargs`: building an LLM API request |
| `call_tool` | functions as values, `**` unpacking, returning an error instead of crashing |
| `make_budget` | closures and `nonlocal`: a limit so an agent can't loop forever |
| `run_calls` (optional stretch) | putting the three together |

Run `python check.py`. Right now every check says `TODO`. Aim for **8/9** (9/9 with the stretch).

Hints, only if you're stuck:
- `build_request`: start with a dict and add keys to it. `"\n".join(...)` joins strings; `dict.update(...)` merges dicts.
- `call_tool`: `name in registry` checks for a key. Calling a function with the wrong arguments raises `TypeError`,
  which you can catch with `try` / `except TypeError`.
- `make_budget`: copy the shape of `make_counter` from the lesson.

---

## Part C — Think (5 min)

**C1.** In `call_tool` you catch `TypeError` for wrong arguments. Suppose a tool has a bug inside it that also raises
`TypeError`. What would your error message tell the agent, and why is that misleading? (No code needed.)

**C2.** `build_request("Hi", "big-model")` doesn't change the model; "big-model" becomes a system rule instead.
Why does that happen, and why is it a *good* thing that `model` is keyword-only?

---

When you're done, say **"review 1.2"**.
