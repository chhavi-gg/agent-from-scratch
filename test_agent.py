import unittest

import tools
from agent import run
from models import call, practice, say
from tools import TOOLS


def script(*turns):
    """A model that says exactly what we tell it to."""
    turns = iter(turns)
    return lambda history, tools: next(turns)


class AgentTest(unittest.TestCase):
    def test_uses_two_tools_then_answers(self):
        answer, history = run(practice, TOOLS, "How long is the workshop in total?")
        self.assertIn("270", answer)
        self.assertEqual([s["name"] for s in history if s["type"] == "function_call"], ["search_notes", "calculator"])

    def test_every_call_gets_a_matching_result(self):
        model = script([call("calculator", {"sum": "1+1"}, 1), call("calculator", {"sum": "2+2"}, 2)], [say("done")])
        _, history = run(model, TOOLS, "two at once")
        results = {s["call_id"]: s["result"][0]["text"] for s in history if s["type"] == "function_result"}
        self.assertEqual(results, {"call_1": "2", "call_2": "4"})

    def test_mistakes_go_back_to_the_model(self):
        for bad in [call("no_such_tool", {}, 1), call("calculator", {"sum": "1/0"}, 1), call("calculator", {"wrong": "x"}, 1)]:
            answer, history = run(script([bad], [say("sorry")]), TOOLS, "x")
            self.assertTrue(history[-2]["result"][0]["text"].startswith("Error"))
            self.assertEqual(answer, "sorry")

    def test_stops_when_it_goes_in_circles(self):
        forever = lambda history, tools: [call("calculator", {"sum": "1+1"}, 1)]
        self.assertIn("too many steps", run(forever, TOOLS, "x", max_steps=3)[0])

    def test_nothing_is_saved_without_a_yes(self):
        before = sorted(tools.NOTES.iterdir())
        _, history = run(script([call("save_note", {"title": "t", "text": "x"}, 1)], [say("ok")]), TOOLS, "x", approve=lambda *_: False)
        self.assertIn("said no", history[-2]["result"][0]["text"])
        self.assertEqual(sorted(tools.NOTES.iterdir()), before)

    def test_calculator_never_runs_code(self):
        for bad in ["__import__('os').getcwd()", "2 ** 9", "'a' * 9", "True + 1"]:
            with self.assertRaises(ValueError):
                tools.calculator(bad)


if __name__ == "__main__":
    unittest.main()
