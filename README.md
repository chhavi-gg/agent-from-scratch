# Agent From Scratch

![A question goes round a loop of model and tools until there is an answer](docs/cover.jpg)

An AI agent is a model, some tools and a loop. Frameworks hide that. Here the loop is one short file, in plain Python, with nothing to install.

```mermaid
flowchart LR
    Q[Question] --> M[Model]
    M -- needs something --> T[Your tool runs]
    T -- result --> M
    M -- knows enough --> A[Answer]
```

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

## Check your changes

```bash
python -m unittest
```

Next: [Agent Patterns](https://github.com/chhavi-gg/agent-patterns), then [Agent Evals](https://github.com/chhavi-gg/agent-evals).

[MIT licence](LICENSE)
