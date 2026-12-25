# Lesson 1.2 — my answers

## Part A — predictions (write these BEFORE running)

| Snippet | My prediction |
|---|---|
| A1 (two lines) | 1,2
 | 1,(2), 3, {c: "4"}
| A2 | error |
| A3 | 2 2 2 |
| A4 | 3 1 |

**If you ran them: what surprised you, and why?**


## Part B

`python check.py` result: __ / 9

Anything you found hard or aren't sure about:


## Part C

### C1
**Answer:**

the call would tell the llm that something is wrong with the argument of llm. which will lead to wrong interpretations of result and llm will try again and again . which will be futile. As the problem lies in the function iself not llm.
### C2
**Answer:**
It happens because the * storeds every argument in form of args. In args everything is stored inside tuple so when we direclty pass the model name it get stored in form of tuple and even model name becomes a part of it so keeping it in form of keyword is necessary.

---

## Review round 1: to do

Fix these three in `toolbox.py`, then run `python check.py` (target 9/9):
- [ ] `build_request`: the rules are joined with `"/n"`. What should the newline character be?
- [ ] `call_tool`: an unknown tool name crashes with `KeyError`. Hint: there are two ways to fix it,
      checking `name in registry` first, or catching `KeyError`. Pick one, and say why (think about your C1 answer).
- [ ] `run_calls`: call it with 1 call and `make_budget(5)`. What happens when the loop finishes without the budget running out?

### Q1
A2 prints an error. Which error, and why does `count += 1` fail even though `count = 0` exists outside the function?

**Answer:**


### Interview question
"What is a closure? Explain why `[lambda: i for i in range(3)]` gives `[2, 2, 2]`, and how you'd make it give `[0, 1, 2]`."

**Answer:**


### Revision (from 1.1)
Without running it, what does this print?
```python
grid = [[0] * 3 for _ in range(3)]
grid[1][2] = 5
print(grid)
```

**Answer:**



