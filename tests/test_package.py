import localllm


def test_package_version() -> None:
    assert localllm.__version__ == "0.1.0"
