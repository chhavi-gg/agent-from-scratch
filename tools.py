"""The things the agent can do. Add a function here to give it a new ability."""
import ast
import operator
from pathlib import Path

NOTES = Path(__file__).parent / "notes"
MATH = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


class Tool:
    def __init__(self, function, about, inputs, needs_approval=False):
        self.function = function
        self.needs_approval = needs_approval
        # This is all the model ever sees of a tool, so the wording matters.
        self.description = {
            "type": "function",
            "name": function.__name__,
            "description": about,
            "parameters": {
                "type": "object",
                "properties": {name: {"type": "string", "description": text} for name, text in inputs.items()},
                "required": list(inputs),
            },
        }


def search_notes(word):
    found = [f"{path.name}: {path.read_text(encoding='utf-8').strip()}"
             for path in sorted(NOTES.glob("*.txt")) if word.lower() in path.read_text(encoding="utf-8").lower()]
    return "\n".join(found) or "Nothing found."


def calculator(sum):
    """Works out a sum without eval(), which would run any code the model wrote."""
    def work(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in MATH:
            return MATH[type(node.op)](work(node.left), work(node.right))
        raise ValueError("only numbers and + - * / are allowed")
    return work(ast.parse(sum, mode="eval").body)


def save_note(title, text):
    name = "".join(c for c in title.lower().replace(" ", "-") if c.isalnum() or c == "-")
    path = NOTES / f"{name}.txt"
    if not name or path.exists():
        raise ValueError("choose a new title")
    path.write_text(text + "\n", encoding="utf-8")
    return f"Saved {path.name}"


TOOLS = {tool.function.__name__: tool for tool in [
    Tool(search_notes, "Find notes that contain a word.", {"word": "One word to look for"}),
    Tool(calculator, "Work out a sum exactly.", {"sum": "For example: 6 * 45"}),
    Tool(save_note, "Save a new note.", {"title": "A short title", "text": "What to save"}, needs_approval=True),
]}
