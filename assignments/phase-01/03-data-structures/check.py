"""
Checks for structures.py. Don't edit this file.

Run:  python check.py
Each check prints PASS, FAIL, or TODO (function not written yet).
"""
import time

from structures import cached_call, dedupe, make_cache_key, word_counts

REQUEST = {"model": "small-model", "messages": [{"role": "user", "content": "Hi"}], "temperature": 0}
SAME_REQUEST_REORDERED = {"temperature": 0, "messages": [{"content": "Hi", "role": "user"}], "model": "small-model"}
OTHER_REQUEST = {"model": "small-model", "messages": [{"role": "user", "content": "Bye"}], "temperature": 0}


def word_counts_basic():
    got = word_counts("The cat and the hat")
    assert got == {"the": 2, "cat": 1, "and": 1, "hat": 1}, f"got {got}"
    assert word_counts("") == {}, f"empty text gave {word_counts('')}"


def dedupe_keeps_first_and_order():
    got = dedupe(["a", "b", "a", "c", "b"])
    assert got == ["a", "b", "c"], f"got {got}"
    assert dedupe([]) == [], f"empty input gave {dedupe([])}"


def dedupe_is_fast_and_ordered_at_scale():
    chunks = [f"chunk {i % 25_000}" for i in range(50_000)]
    start = time.perf_counter()
    got = dedupe(chunks)
    seconds = time.perf_counter() - start
    assert got == [f"chunk {i}" for i in range(25_000)], "wrong result, or wrong order, on the large input"
    assert seconds < 1.0, f"took {seconds:.1f} s for 50,000 chunks; that's too slow"


def cache_key_is_hashable_and_stable():
    key = make_cache_key(REQUEST)
    try:
        hash(key)
    except TypeError:
        raise AssertionError(f"the key {key!r} isn't hashable")
    assert make_cache_key(SAME_REQUEST_REORDERED) == key, "the same request, written in a different order, gave a different key"
    assert make_cache_key(OTHER_REQUEST) != key, "two different requests gave the same key"


def cached_call_skips_repeat_calls():
    calls = []

    def fake_llm(request):
        calls.append(request)
        return "answer to " + request["messages"][-1]["content"]

    cache = {}
    first = cached_call(cache, REQUEST, fake_llm)
    again = cached_call(cache, SAME_REQUEST_REORDERED, fake_llm)
    assert first == again == "answer to Hi", f"got {first!r} and {again!r}"
    assert len(calls) == 1, f"the LLM was called {len(calls)} times for the same request; it should be 1"
    other = cached_call(cache, OTHER_REQUEST, fake_llm)
    assert other == "answer to Bye" and len(calls) == 2, f"got {other!r} after {len(calls)} LLM calls"
    assert len(cache) == 2, f"the cache holds {len(cache)} entries; it should hold 2"


CHECKS = [
    word_counts_basic,
    dedupe_keeps_first_and_order,
    dedupe_is_fast_and_ordered_at_scale,
    cache_key_is_hashable_and_stable,
    cached_call_skips_repeat_calls,
]

if __name__ == "__main__":
    passed = 0
    for check in CHECKS:
        try:
            check()
        except NotImplementedError:
            print(f"TODO  {check.__name__}")
        except AssertionError as error:
            print(f"FAIL  {check.__name__}: {error}")
        except Exception as error:
            print(f"FAIL  {check.__name__}: raised {type(error).__name__}: {error}")
        else:
            print(f"PASS  {check.__name__}")
            passed += 1
    print(f"\n{passed}/{len(CHECKS)} checks passed")
