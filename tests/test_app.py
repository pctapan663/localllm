from localllm.app import create_app


def test_landing_page() -> None:
    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        response = client.get("/")

    assert response.status_code == 200
    assert b"LocalLLM" in response.data
