"""
Lesson 1.2, Part B. A tiny toolbox for an AI agent, with no AI in it yet.

When an LLM wants to use a tool, it replies with the tool's name and a dict of arguments, for example
    {"name": "add", "arguments": {"a": 2, "b": 3}}
Your code finds the real Python function and calls it. That's what you build here.

Fill in the functions marked TODO, in order. Don't edit check.py.
Run the checks from this folder:  python check.py
"""


# ---- Two example tools (already written) ----

def add(a, b):
    return a + b


def get_weather(city, unit="C"):
    return f"{city}: 22 {unit}"


# ---- Your code ----

def build_request(prompt, *system_rules, model="small-model", **options):
    """Build the JSON body you would send to an LLM API.

    build_request("Hi", "Be brief.", "Answer in English.", model="big-model", temperature=0)
    returns
        {"model": "big-model",
         "system": "Be brief.\\nAnswer in English.",
         "messages": [{"role": "user", "content": "Hi"}],
         "temperature": 0}

    - Join the system rules with a newline. If there are none, leave the "system" key out entirely.
    - Every extra keyword argument (temperature, max_tokens, ...) becomes its own key in the dict.
    """
    response={}
    response["model"]=model
    if system_rules:
        response["system"]="\n".join(system_rules)
    messages=[{}]
    messages[0]["role"]="user"
    messages[0]["content"]=prompt
    response["messages"]=messages
    for i ,j in options.items():
        response[i]=j

    return response
    raise NotImplementedError("TODO")


def call_tool(registry, name, arguments):
    """Run the tool called `name`, passing the dict `arguments` as keyword arguments.

    `registry` maps tool names to functions, for example {"add": add}.
    Return {"ok": True, "result": <the tool's return value>} on success.
    Never crash. Return {"ok": False, "error": "<message>"} when:
      - no tool has that name (put the name in the message), or
      - the arguments don't fit the function (missing, extra or misnamed).
    """
    if name  not in registry:
        return {"ok":False , "error": f"unknown tool: {name}"}

    result=""
    try:
        result=registry[name](**arguments)
    except TypeError as e:
         return {"ok": False, "error": str(e)}
    return  {"ok": True, "result": result}
    raise NotImplementedError("TODO")


def make_budget(max_calls):
    """Return a function that answers "may the agent make one more call?".

    Each call to the returned function uses up one unit and returns True,
    until max_calls units are used; after that it returns False.
    Two budgets from separate make_budget calls must not affect each other.
    """
    count = 0
    def check_limit():
        nonlocal count
        if(count<max_calls):
            count=count+1
            return True
        else:
            return False
    return check_limit
    

    raise NotImplementedError("TODO")


def run_calls(registry, calls, budget):
    """STRETCH (optional). Run a list of tool calls in order, like an agent executing a plan.

    `calls` is a list of {"name": ..., "arguments": {...}} dicts; `budget` is a function from make_budget.
    Before each call, ask budget(). If it says no, stop. Return the list of call_tool results so far.
    """
    lists=[]
    for i in range (len(calls)):
        if budget():
            lists.append(call_tool(registry,calls[i]["name"],calls[i]["arguments"]))
        else :
            break
    return lists

    
    


    
    

    
    raise NotImplementedError("TODO")

