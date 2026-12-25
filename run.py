"""Run it:  python run.py "How long is the workshop in total?" """
import os
import sys

from agent import run
from models import gemini, practice
from tools import TOOLS


def show(step):
    if step["type"] == "function_call":
        print(f"  uses    {step['name']}({', '.join(repr(value) for value in step['arguments'].values())})")
    elif step["type"] == "function_result":
        print(f"  gets    {step['result'][0]['text']}")


def ask_first(name, arguments):
    return input(f"  allow   {name} {arguments}? (y/n) ").strip().lower() == "y"


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "How long is the workshop in total?"
    model = gemini if os.environ.get("GEMINI_API_KEY") else practice
    if model is practice:
        print("No GEMINI_API_KEY found, so this is the practice model. It only knows the workshop question.\n")
    print(question)
    answer, _ = run(model, TOOLS, question, approve=ask_first, show=show)
    print(f"  answer  {answer}")
