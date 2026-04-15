from src.app.main import get_message


def test_get_message_returns_expected_text() -> None:
    assert get_message() == "hello git workflow"


def test_get_message_returns_string() -> None:
    assert isinstance(get_message(), str)


def test_get_message_is_not_empty() -> None:
    assert get_message() != ""
