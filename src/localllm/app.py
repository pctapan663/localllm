import ollama
from flask import Flask, jsonify, render_template, request

from localllm.test_all import ask


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def landing_page():
        return render_template("index.html")

    @app.post("/ask")
    def ask_ollama():
        data = request.get_json(silent=True) or {}
        query = str(data.get("query", "")).strip()
        if not query:
            return jsonify(error="Please enter a query."), 400

        try:
            answer = ask(query)
        except ollama.ResponseError as err:
            return jsonify(error=f"Ollama error: {err.error}"), 502
        except ConnectionError:
            return jsonify(
                error="Could not reach Ollama at http://localhost:11434. Is it running?"
            ), 503

        return jsonify(answer=answer)

    return app


app = create_app()


def main() -> None:
    app.run(debug=True)
