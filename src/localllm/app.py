from flask import Flask, render_template


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def landing_page():
        return render_template("index.html")

    return app


app = create_app()


def main() -> None:
    app.run(debug=True)
