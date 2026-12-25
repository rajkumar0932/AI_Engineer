"""
Lesson 1.3, Part B. Data structures in a RAG and LLM pipeline.

Before documents go into a RAG system, they're split into chunks and duplicate chunks are removed.
And every LLM call costs money, so a repeated request should be answered from a cache.
You'll build small versions of both.

Fill in the four functions marked TODO, in order. Don't edit check.py.
Run the checks from this folder:  python check.py
"""
import json  # you'll need this in make_cache_key


def word_counts(text):
    """Count how often each word appears. Lowercase everything; split on whitespace.

    word_counts("The cat and the hat")  ->  {"the": 2, "cat": 1, "and": 1, "hat": 1}
    word_counts("")                     ->  {}
    """
    raise NotImplementedError("TODO")


def dedupe(chunks):
    """Return the chunks with duplicates removed, keeping the FIRST occurrence and the original order.

    dedupe(["a", "b", "a", "c", "b"])  ->  ["a", "b", "c"]

    It must stay fast on large inputs: 50,000 chunks in well under a second.
    """
    raise NotImplementedError("TODO")


def make_cache_key(request):
    """Turn an LLM request dict into a key that can be used in a dict.

    `request` looks like what build_request made in Lesson 1.2:
        {"model": "small-model", "messages": [{"role": "user", "content": "Hi"}], "temperature": 0}

    Rules:
      - The key must be hashable. A dict can't be a dict key, and neither can a list.
      - The same request must give the same key, even if its keys are written in a different order.
      - Different requests must give different keys.
    """
    raise NotImplementedError("TODO")


def cached_call(cache, request, call_llm):
    """Answer `request` from `cache` if possible; otherwise call the LLM and remember the answer.

    `cache` is a dict. `call_llm` is a function that takes a request and returns the answer text.
    Use make_cache_key to get the key. Never call call_llm for a request that's already in the cache.
    """
    raise NotImplementedError("TODO")
