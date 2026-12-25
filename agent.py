"""An AI agent is a model, some tools, and a loop. This file is the loop."""


def run(model, tools, question, max_steps=8, approve=lambda name, arguments: True, show=lambda step: None):
    """Ask the model what to do, do it, tell it what happened. Repeat until it answers."""
    history = [{"type": "user_input", "content": question}]
    for _ in range(max_steps):
        steps = model(history, [tool.description for tool in tools.values()])
        history += steps
        for step in steps:
            show(step)

        calls = [step for step in steps if step["type"] == "function_call"]
        if not calls:
            return text_of(steps), history

        for call in calls:
            result = {
                "type": "function_result",
                "name": call["name"],
                "call_id": call["id"],
                "result": [{"type": "text", "text": use(tools, call, approve)}],
            }
            history.append(result)
            show(result)
    return "Stopped: too many steps.", history


def use(tools, call, approve):
    """Run one tool. A problem goes back to the model as text, so it can try something else."""
    tool = tools.get(call["name"])
    if tool is None:
        return f"Error: there is no tool called {call['name']}."
    if tool.needs_approval and not approve(call["name"], call["arguments"]):
        return "Error: the person said no. Do not try again."
    try:
        return str(tool.function(**call["arguments"]))
    except Exception as error:
        return f"Error: {error}"


def text_of(steps):
    return "".join(
        part["text"]
        for step in steps if step["type"] == "model_output"
        for part in step["content"] if part["type"] == "text"
    )
