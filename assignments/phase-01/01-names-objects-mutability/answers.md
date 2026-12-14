# Lesson 1.1 — my answers

## Part A — predictions (write these BEFORE running)

| Snippet | My prediction | Actual output | Right? |
|---|---|---|---|
| A1 |[1,2,3,4] [1,2,3]| `[1, 2, 3, 4] [1, 2, 3]` | Yes |
| A2 | [1,2,3,4] [1,2,3,4]| `[1, 2, 3, 4] [1, 2, 3, 4]` | Yes |
| A3 | [[1,0,0],[0,0,0],[0,0,0]]| `[[1, 0, 0], [1, 0, 0], [1, 0, 0]]` | **No** |
| A4 |(1 ,[2,3,4]) | `(1, [2, 3, 4])` | Yes |
| A5 |[1,2] []| `[1, 2]` then `[]` | Yes |

(Actual outputs filled in by Claude on 2026-12-15.)

**Why I was wrong (for each miss):**


## Part B — the three bugs

### Bug 1
- Symptom: chat box is not seperated for each user.
- Cause: if passes no argument by 2 new user they point to same box
- Fix: initialize list with null and create another array inside if array is null

### Bug 2
- Symptom: checkpoint keeps changing
- Cause: we create shallow copy of checkpoint not deep copy
- Fix: create deep copy

### Bug 3
- Symptom: in restore function same snapshot may not restore many time because e never did deep copy
- Cause: we directly assign it to a varianble
- Fix: do deep copy first then pass it to variable

## Part C6
if caller passes there own list then since we are not copying any list same list get modified from both side.Even without append method  but deep copy assigned will give own data for store to have.

---

## Review round 1: still to answer

Part B and Part C are reviewed (see PROGRESS.md). Answer the items below here, then say "review 1.1".

### Part A
Run the five snippets from the README. Fill in the "Actual output" and "Right?" columns in the table at the top,
and explain A3 under "Why I was wrong".
Hint: count how many list objects `[[0] * 3] * 3` creates.

### Q1
In `restore`, would a shallow copy, `list(snapshot)`, have been enough? Which check would fail, and why?

**Answer:**


### Q2
A conversation reaches 1,000 messages and the agent checkpoints after every turn.
With deep copies, roughly how much copying is that in total?
What one-line change to `edit_last_message` would make shallow copies safe, and why does it work?

**Answer:**


### Q3
In a Python prompt, type this buggy version, call it twice, then run `print(add_message.__defaults__)`.
```python
def add_message(msg, history=[]):
    history.append(msg)
    return history
```
What do you see? What does it tell you about where the default list is stored?

**Answer:**


### Interview question
"Is Python pass-by-value or pass-by-reference?" Answer as you would in an interview: 3–4 sentences and a tiny example.

**Answer:**


### From the diagnostic (small)
- Corrected SQL query for diagnostic Q9:
- Background (diagnostic Q0): which language and kind of project did you use Postgres and JWT in?

