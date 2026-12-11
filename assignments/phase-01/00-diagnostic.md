# Diagnostic — Phase 1

**Purpose:** find out what you already know, so we move fast where you're strong and slow down where you're not.
This isn't something you pass or fail.

**Rules**
- About 30–40 minutes. Do it **before** the Lesson 1.1 exercise.
- No running code, no searching, no AI. Write what you know right now.
- "I don't know" is a useful answer. A guess is fine if you mark it as a guess.
- Write your answers under each question, then say "review 1.1".

---

### 0. Background
How long have you written Python, and what have you built with it (scripts, web apps, competitive programming, data work…)?
Which other languages do you use?

**Answer:**


### 1. Comprehensions
What do these print?
```python
print([x * 2 for x in range(6) if x % 2])
print({w: len(w) for w in ["ab", "c"]})
```

**Answer:**


### 2. `*args` and `**kwargs`
What does this print?
```python
def f(a, *args, b=0, **kwargs):
    print(a, args, b, kwargs)

f(1, 2, 3, b=4, c=5)
```

**Answer:**


### 3. Decorators
What is a decorator? Write one called `timed` that prints how long the decorated function took to run.

**Answer:**


### 4. Generators
What's the difference between a function that builds and returns a list and one that uses `yield`?
Give one situation where the `yield` version is clearly better.

**Answer:**


### 5. Classes
What does this print, and why? How would you fix it?
```python
class Agent:
    tools = []

    def add_tool(self, tool):
        self.tools.append(tool)

a, b = Agent(), Agent()
a.add_tool("search")
print(b.tools)
```

**Answer:**


### 6. Context managers
What does `with open("f.txt") as f:` guarantee that `f = open("f.txt")` does not?
How would you write your own context manager?

**Answer:**


### 7. Concurrency
You need to call a slow web API 50 times. Why can `asyncio` make this much faster than a plain loop?
Name a kind of task where `asyncio` would **not** help, and what you'd use instead.

**Answer:**


### 8. Type hints and validation
Python doesn't enforce type hints when the program runs. So what are they for?
What does a library like Pydantic add on top?

**Answer:**


### 9. SQL
Tables: `customers(id, name)` and `orders(id, customer_id, amount)`.
Write a query that returns each customer's name and total order amount, only for customers whose total is over 1000,
largest total first.

**Answer:**


### 10. HTTP
(a) What's the difference between GET and POST?
(b) What do status codes 401 and 403 mean, and how are they different?
(c) In one or two sentences, what is a REST API?

**Answer:**


### 11. Tools — rate yourself
0 = never used · 1 = followed a tutorial · 2 = used in a real project · 3 = could teach it

| Tool | 0–3 |
|---|---|
| Virtual environments / pip | |
| Git (branch, merge, rebase, pull requests) | |
| Linux command line | |
| asyncio | |
| Docker | |
| pytest | |
| FastAPI, Flask or Django | |
| PostgreSQL or MySQL | |
| Redis | |
| JWT / OAuth | |
