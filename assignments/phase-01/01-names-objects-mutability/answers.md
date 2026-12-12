# Lesson 1.1 — my answers

## Part A — predictions (write these BEFORE running)

| Snippet | My prediction | Actual output | Right? |
|---|---|---|---|
| A1 |[1,2,3,4] [1,2,3]| | |
| A2 | [1,2,3,4] [1,2,3,4]| | |
| A3 | [[1,0,0],[0,0,0],[0,0,0]]| | |
| A4 |(1 ,[2,3,4]) | | |
| A5 |[1,2] []| | |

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

