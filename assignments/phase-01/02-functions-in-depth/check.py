"""
Checks for toolbox.py. Don't edit this file.

Run:  python check.py
Each check prints PASS, FAIL, or TODO (function not written yet).
"""
from toolbox import add, build_request, call_tool, get_weather, make_budget, run_calls

REGISTRY = {"add": add, "get_weather": get_weather}


def build_request_minimal():
    got = build_request("Hi")
    want = {"model": "small-model", "messages": [{"role": "user", "content": "Hi"}]}
    assert got == want, f"got {got}"


def build_request_full():
    got = build_request("Hi", "Be brief.", "Answer in English.", model="big-model", temperature=0)
    want = {
        "model": "big-model",
        "system": "Be brief.\nAnswer in English.",
        "messages": [{"role": "user", "content": "Hi"}],
        "temperature": 0,
    }
    assert got == want, f"got {got}"


def build_request_model_is_keyword_only():
    got = build_request("Hi", "big-model")
    assert got["model"] == "small-model" and got.get("system") == "big-model", f"got {got}"


def call_tool_success():
    got = call_tool(REGISTRY, "add", {"a": 2, "b": 3})
    assert got == {"ok": True, "result": 5}, f"got {got}"
    got = call_tool(REGISTRY, "get_weather", {"city": "Pune"})
    assert got == {"ok": True, "result": "Pune: 22 C"}, f"got {got}"


def call_tool_unknown_name():
    got = call_tool(REGISTRY, "delete_database", {})
    assert got["ok"] is False and "delete_database" in got["error"], f"got {got}"


def call_tool_bad_arguments():
    for bad in ({"a": 2}, {"a": 1, "b": 2, "c": 3}, {"x": 1, "y": 2}):
        got = call_tool(REGISTRY, "add", bad)
        assert got["ok"] is False and got["error"], f"arguments {bad} gave {got}"


def budget_counts_down():
    spend = make_budget(2)
    got = [spend(), spend(), spend()]
    assert got == [True, True, False], f"got {got}"
    assert make_budget(0)() is False, "make_budget(0) should refuse the very first call"


def budgets_are_independent():
    first, second = make_budget(1), make_budget(1)
    first()
    assert second() is True, "spending from one budget used up another"


def stretch_run_calls_stops_at_budget():
    calls = [
        {"name": "add", "arguments": {"a": 1, "b": 1}},
        {"name": "nope", "arguments": {}},
        {"name": "add", "arguments": {"a": 2, "b": 2}},
    ]
    got = run_calls(REGISTRY, calls, make_budget(2))
    assert len(got) == 2 and got[0] == {"ok": True, "result": 2} and got[1]["ok"] is False, f"got {got}"


CHECKS = [
    build_request_minimal,
    build_request_full,
    build_request_model_is_keyword_only,
    call_tool_success,
    call_tool_unknown_name,
    call_tool_bad_arguments,
    budget_counts_down,
    budgets_are_independent,
    stretch_run_calls_stops_at_budget,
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
    print(f"\n{passed}/{len(CHECKS)} checks passed (the last one is the optional stretch)")
