"""Root-level Flask entry point for common launch configurations."""

from localllm.app import app

if __name__ == "__main__":
    app.run(debug=True)
