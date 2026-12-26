# Agent From Scratch

![A question goes to the model, which uses tools in a loop until it knows enough](docs/cover.jpg)

An AI agent is a model, some tools and a loop. Frameworks hide that. Here the loop is one short file, in plain Python, with nothing to install.

| Before you start | |
| --- | --- |
| **Who it's for** | People who have called a model once and want to know what an agent really is |
| **Know first** | Simple Python: functions, lists and loops |
| **Why it matters** | Frameworks change often. The loop underneath them stays much the same |
| **At the end** | You can read any agent framework and find the loop in it |
| **Time and cost** | About 2 hours, free with the practice model |

## Run it

```bash
python run.py
```

```text
How long is the workshop in total?
  uses    search_notes('workshop')
  gets    workshop.txt: The workshop has 6 sessions. Each session is 45 minutes.
  uses    calculator('6 * 45')
  gets    270
  answer  The workshop is 270 minutes long in total.
```

Without a key you get a practice model. It is a few rules that know this one question, so you can watch the loop for free.

For a real model, set `GEMINI_API_KEY` ([get one here](https://aistudio.google.com/apikey)) and ask anything:

```bash
python run.py "How many people fit in the room? Save that as a note."
```

## What to read, in order

| File | What it shows |
| --- | --- |
| [agent.py](agent.py) | The loop |
| [tools.py](tools.py) | What the agent can do: search notes, do sums, save a note |
| [models.py](models.py) | Gemini and the practice model |

## Four habits worth copying

- **Limit the steps.** Without a limit, a confused agent can go round forever and cost money.
- **Send mistakes back.** When a tool fails, the model reads the error and can try again.
- **Ask before changing anything.** `save_note` waits for your yes. Reading does not.
- **Never run code the model wrote.** The calculator allows numbers and `+ - * /`, and nothing else.

## Make it yours

Write a function in `tools.py`, add it to the list, and describe it clearly. The description is all the model sees.

## Three ideas to try

- **Easy:** Add a tool that tells today's date.
- **Medium:** Add a tool that reads a list only you have, such as your timetable.
- **Harder:** Add a tool that changes something, make it ask first, and write down three ways it could go wrong.

## Where this is used at work

AI engineers spend a lot of time here: giving a model tools, limiting its steps and reading what it did when it goes wrong.

## Next step

Try ten different jobs in [Ten AI Agent Projects](https://github.com/chhavi-gg/ten-agent-projects), or see the whole route in [the AI path](https://github.com/chhavi-gg/agentic-ai-learning-path).

## Check your changes

```bash
python -m unittest
```

Next: [Agent Patterns](https://github.com/chhavi-gg/agent-patterns), then [Agent Evals](https://github.com/chhavi-gg/agent-evals).

[MIT licence](LICENSE)
