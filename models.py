"""Two models with the same shape: (history, tools) in, a list of steps out."""
import json
import os
import re
import sys
import urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = os.environ.get("GEMINI_MODEL", "gemini-helium")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # So emoji also work when you save the output to a file on Windows.


def gemini(history, tools):
    """The real thing. The whole history is sent every time, because the model remembers nothing."""
    body = {"model": MODEL, "store": False, "input": history, "tools": tools}
    request = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Content-Type": "application/json",
        "x-goog-api-key": os.environ["GEMINI_API_KEY"],
        "Api-Revision": "2026-05-20",
    })
    with urllib.request.urlopen(request, timeout=90) as response:
        return json.load(response)["steps"]


def practice(history, tools):
    """Not AI. A few rules that answer one question, so you can watch the loop without a key."""
    results = [step["result"][0]["text"] for step in history if step["type"] == "function_result"]
    if not results:
        return [call("search_notes", {"word": "workshop"}, 1)]
    if len(results) == 1:
        numbers = re.findall(r"\d+", results[0])
        if len(numbers) < 2:
            return [say("I couldn't find that in the notes.")]
        return [call("calculator", {"sum": f"{numbers[0]} * {numbers[1]}"}, 2)]
    return [say(f"The workshop is {results[1]} minutes long in total.")]


def call(name, arguments, number):
    return {"type": "function_call", "id": f"call_{number}", "name": name, "arguments": arguments}


def say(text):
    return {"type": "model_output", "content": [{"type": "text", "text": text}]}
