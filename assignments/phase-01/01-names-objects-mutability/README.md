# Lesson 1.1 exercise — names, objects and mutability

**Time:** about 1 hour · **Needs:** Python only, no packages · **Write your answers in** [answers.md](answers.md)

The four rules from the lesson, for reference:
1. Assignment never copies. It points a name at an object.
2. `is` asks "same object?"; `==` asks "same value?".
3. Mutable objects (list, dict, set) change in place; immutable ones (int, str, tuple) never do.
4. A function gets references to the caller's objects: mutating an argument is visible to the caller, rebinding it is not.

---

## Part A — Predict (15 min)

For each snippet, write your prediction in `answers.md` **before** running anything.
Then run all five. For every prediction you got wrong, explain why in one or two sentences,
using the words *name*, *object*, and *mutate* or *rebind*.

```python
# A1
a = [1, 2, 3]
b = a
a = a + [4]
print(a, b)
```

```python
# A2
a = [1, 2, 3]
b = a
a += [4]
print(a, b)
```

```python
# A3
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)
```

```python
# A4
t = (1, [2, 3])
t[1].append(4)
print(t)
```

```python
# A5
def reset(items):
    items = []

def clear(items):
    items.clear()

xs = [1, 2]
reset(xs)
print(xs)
clear(xs)
print(xs)
```

---

## Part B — Debug a chatbot's memory (45 min)

[chat_store.py](chat_store.py) is an in-memory store for a multi-user chatbot. Each user has their own
conversation history, and the agent can **checkpoint** a history and **restore** it later
(agent frameworks do exactly this; you'll meet it again in Phase 4).

It has **3 bugs**, all caused by how names, objects and copies work.

1. Run the checks from this folder: `python check.py`. Right now all 3 fail.
2. Fix each bug with the **smallest change you can**. Don't redesign the file, and don't edit `check.py`.
3. Run `python check.py` again until you see `3/3 checks passed`.
4. For each bug, write in `answers.md`: the **symptom** (what a user would notice), the **cause**
   (in terms of names and objects), and your **fix**.

Hint, only if you're stuck: add `print(id(...))` calls to see which names point to the same object.

---

## Part C — Think (5 min)

After your fix, `add_message` still accepts an optional starting `history` list from the caller.
If a caller passes in their own list and then keeps using that list, what can go wrong?
Should the store copy it? What would copying cost? Write a short answer in `answers.md`.

---

When you're done, say **"review 1.1"**.
