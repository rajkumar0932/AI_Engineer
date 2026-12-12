"""
Lesson 1.1, Part B. An in-memory store for a multi-user chatbot.

- `store` is a dict that maps each user_id to that user's history: a list of message dicts.
- The agent can take a checkpoint of one user's history and restore it later.

This file has 3 bugs, all caused by how Python names, objects and copies work.
Fix each with the smallest change you can. Don't edit check.py.

Run the checks from this folder:  python check.py
"""
import copy

def new_message(role, content):
    return {"role": role, "content": content}


def add_message(store, user_id, message, history=None):
    """Append message to user_id's history.

    If this is the user's first message, their history starts as `history`
    (an optional starting history; empty by default).
    
    """
    if history is None:
        history= []
    if user_id not in store:
        store[user_id] = history
    store[user_id].append(message)


def edit_last_message(store, user_id, new_content):
    """The user edited their last message, like editing a prompt in a chat app."""
    store[user_id][-1]["content"] = new_content


def checkpoint(store, user_id):
    """Return a snapshot of user_id's history that later changes to the history cannot affect."""
    return copy.deepcopy(store[user_id])


def restore(store, user_id, snapshot):
    """Roll user_id's history back to `snapshot`. The same snapshot may be restored many times."""
    store[user_id] = copy.deepcopy(snapshot)
