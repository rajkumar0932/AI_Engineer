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
2, 6, 10
"ab": 2
"c": 1


### 2. `*args` and `**kwargs`
What does this print?
```python
def f(a, *args, b=0, **kwargs):
    print(a, args, b, kwargs)

f(1, 2, 3, b=4, c=5)
```

**Answer:**
donot know


### 3. Decorators
What is a decorator? Write one called `timed` that prints how long the decorated function took to run.

**Answer:**
donot know


### 4. Generators
What's the difference between a function that builds and returns a list and one that uses `yield`?
Give one situation where the `yield` version is clearly better.

**Answer:**
donot know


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
donot know


### 6. Context managers
What does `with open("f.txt") as f:` guarantee that `f = open("f.txt")` does not?
How would you write your own context manager?

**Answer:**
donot know


### 7. Concurrency
You need to call a slow web API 50 times. Why can `asyncio` make this much faster than a plain loop?
Name a kind of task where `asyncio` would **not** help, and what you'd use instead.

**Answer:**
donot know


### 8. Type hints and validation
Python doesn't enforce type hints when the program runs. So what are they for?
What does a library like Pydantic add on top?

**Answer:**
donot know


### 9. SQL
Tables: `customers(id, name)` and `orders(id, customer_id, amount)`.
Write a query that returns each customer's name and total order amount, only for customers whose total is over 1000,
largest total first.

**Answer:**
 
SELECT a.name AS NAME , SUM(b.amount) AS total_order FROM customers a INNER JOIN orders b ON a.id = b.id GROUP BY a.id HAVING  sum(b.amount)>1000 DESC;

### 10. HTTP
(a) What's the difference between GET and POST?
(b) What do status codes 401 and 403 mean, and how are they different?
(c) In one or two sentences, what is a REST API?

**Answer:**
GET - fetch data from db
post - instert data  from db
401-authentication error
403- authoriation error
representional state transfer is an api design method which gives a widely followed ways of writing apis from the user 
like statelessness, modularity etc.


### 11. Tools — rate yourself
0 = never used · 1 = followed a tutorial · 2 = used in a real project · 3 = could teach it

| Tool | 0–3 |
|---|---|
| Virtual environments / pip | 0 |
| Git (branch, merge, rebase, pull requests) |1 |
| Linux command line | 0 |
| asyncio | 0 |
| Docker | 1 |
| pytest |0  |
| FastAPI, Flask or Django |  0 |
| PostgreSQL or MySQL |2  |
| Redis | 1 |
| JWT / OAuth | 2 |
