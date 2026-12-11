"""
Checks for chat_store.py. Don't edit this file.

Run:  python check.py
Each check runs on its own and prints PASS or FAIL, so one bug doesn't hide another.
"""
from chat_store import add_message, checkpoint, edit_last_message, new_message, restore


def users_are_isolated():
    store = {}
    add_message(store, "alice", new_message("user", "my card number is 4111"))
    add_message(store, "bob", new_message("user", "hello"))
    assert store["bob"] == [new_message("user", "hello")], f"bob's history is {store['bob']}"


def checkpoint_survives_edits():
    store = {}
    add_message(store, "carol", new_message("user", "draft"))
    snap = checkpoint(store, "carol")
    edit_last_message(store, "carol", "edited")
    assert snap[-1]["content"] == "draft", f"the checkpoint changed after an edit: {snap}"


def restore_is_repeatable():
    store = {}
    add_message(store, "dave", new_message("user", "q1"))
    snap = checkpoint(store, "dave")

    restore(store, "dave", snap)
    add_message(store, "dave", new_message("assistant", "a1"))
    restore(store, "dave", snap)
    assert len(store["dave"]) == 1, f"after restoring twice, history is {store['dave']}"

    edit_last_message(store, "dave", "changed")
    restore(store, "dave", snap)
    assert store["dave"][0]["content"] == "q1", f"after an edit and a third restore, history is {store['dave']}"


CHECKS = [users_are_isolated, checkpoint_survives_edits, restore_is_repeatable]

if __name__ == "__main__":
    passed = 0
    for check in CHECKS:
        try:
            check()
        except AssertionError as error:
            print(f"FAIL  {check.__name__}: {error}")
        else:
            print(f"PASS  {check.__name__}")
            passed += 1
    print(f"\n{passed}/{len(CHECKS)} checks passed")
