# LocalLLM

A basic Python project for local LLM experiments.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
localllm
```

If using Flask directly:

```bash
flask --app localllm.app run
# Or use the root entry point:
flask --app app run
```

Run these commands from the project directory and ensure the virtual environment
is active. In VS Code, select the interpreter at `.venv/bin/python`.


GIT Commands:
>> git add .
>> git commit -am "Hello"
>> push --set-updtream origin main


ansuman