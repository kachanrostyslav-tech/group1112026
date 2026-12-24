from utils.decorators import (
    add,
    add_prefix,
    get_error,
    get_message,
    greet,
    is_even,
    multiply,
)


def test_add_returns_packed_number():
    assert add(2, 3) == {"result": 5, "status": "success"}


def test_multiply_returns_packed_number():
    assert multiply(4, 6) == {"result": 24, "status": "success"}


def test_greet_returns_packed_string():
    assert greet("Olya") == {"result": "Hello, Olya!", "status": "success"}


def test_is_even_returns_packed_bool():
    assert is_even(7) == {"result": False, "status": "success"}


def test_get_message_has_info_prefix():
    assert get_message() == "[INFO] Application started"


def test_get_error_has_error_prefix_and_uses_arguments():
    assert get_error(404) == "[ERROR] Failed with code 404"


def test_add_prefix_works_with_any_prefix():
    @add_prefix(">>>")
    def hello():
        return "hi"

    assert hello() == ">>> hi"
