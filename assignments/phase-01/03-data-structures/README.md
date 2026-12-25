# Lesson 1.3 exercise — data structures, Big-O and hashing

**Time:** about 1 hour · **Needs:** Python only, no packages · **Write your answers in** [answers.md](answers.md)

The key ideas from the lesson:
1. `x in a_list` checks items one by one: **O(n)**. `x in a_set` and `key in a_dict` jump straight to the right place: **O(1)** on average.
2. Dicts and sets find things by **hashing**: `hash(key)` turns the key into a number that says where to look.
3. Only **hashable** objects can be dict keys or set members. In practice that means immutable ones:
   int, str, tuple (of hashable things). Lists and dicts are not hashable.
4. A set has no duplicates. A dict keeps keys in the order they were added; a set doesn't keep any order you can rely on.
5. Built-in operations call "dunder" methods: `len(x)` calls `x.__len__()`, `a in b` calls `b.__contains__(a)`,
   `hash(x)` calls `x.__hash__()`. Each type decides how fast its own version is.

---

## Part A — Predict (10 min)

Write your predictions in `answers.md`. If a line raises an error, write which error.

```python
# A1
s = {3, 1, 3, 2, 1}
print(len(s))
```

```python
# A2
d = {}
d[(1, 2)] = "tuple key"
d[[1, 2]] = "list key"
```

```python
# A3
print({"a": 1, "b": 2} == {"b": 2, "a": 1}, [1, 2] == [2, 1])
```

```python
# A4
counts = {"cat": 2}
print(counts.get("cat", 0), counts.get("dog", 0))
print(counts["dog"])
```

```python
# A5
names = ["asha", "ravi", "meena"]
print("ravi" in names, "ravi" in set(names), "asha" in {"asha": 1})
```

---

## Part B — A RAG cleaner and an LLM cache (45 min)

Fill in [structures.py](structures.py), in order:

| Function | What it practises |
|---|---|
| `word_counts` | building a dict, `dict.get` with a default |
| `dedupe` | a set for fast "have I seen this?", plus a list to keep the order |
| `make_cache_key` | turning an unhashable dict into something hashable |
| `cached_call` | a real LLM cache: never pay twice for the same request |

Run `python check.py`. Right now every check says `TODO`. Aim for **5/5**.

Hints, only if you're stuck (exact syntax included):
- `word_counts`: `text.lower().split()` gives the list of words.
  `counts.get(word, 0)` gives the count so far, or `0` if the word is new.
- `dedupe`: keep **two** things: a list for the result (it keeps the order) and a set of chunks seen so far
  (it makes `in` fast). Note that `list(set(chunks))` removes duplicates but scrambles the order, and the check catches that.
- `make_cache_key`: `json.dumps(request, sort_keys=True)` turns a dict into a string, sorting the keys at every level.
  Strings are hashable.
- `cached_call`: use `key in cache` to test, `cache[key]` to read, and `cache[key] = answer` to store.

---

## Part C — Think (5 min)

**C1.** Your cache is a dict held in memory. What happens to it when the program restarts?
And what happens to the computer's memory if a million different prompts arrive?

**C2.** Why can't a list be a dict key? Use Lesson 1.1's idea: what would go wrong if you could change
a key's contents *after* putting it in the dict?

---

When you're done, say **"review 1.3"**.
