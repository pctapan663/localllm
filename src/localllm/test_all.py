# sdsd tapas
"""Quick check that the local Ollama server answers.

Run with:  python src/localllm/test_all.py [model] [prompt]
"""

import sys

import ollama

DEFAULT_MODEL = "llama3.2"
DEFAULT_PROMPT = "How many days to shristmas?"


def ask(prompt: str, model: str = DEFAULT_MODEL) -> str:
    """Send one prompt to the local Ollama server and return its reply."""
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.message.content


def main() -> None:
    model = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_MODEL
    prompt = " ".join(sys.argv[2:]) or DEFAULT_PROMPT

    print(f"Model:  {model}")
    print(f"Prompt: {prompt}\n")
    try:
        print(ask(prompt, model))
    except ollama.ResponseError as err:
        sys.exit(f"Ollama error: {err.error}")
    except ConnectionError:
        sys.exit("Could not reach Ollama at http://localhost:11434. Is it running?")


if __name__ == "__main__":
    main()
