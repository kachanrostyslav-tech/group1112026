from utils.decorators import add, greet, is_even, multiply


def test_add_returns_packed_number():
    assert add(2, 3) == {"result": 5, "status": "success"}


def test_multiply_returns_packed_number():
    assert multiply(4, 6) == {"result": 24, "status": "success"}


def test_greet_returns_packed_string():
    assert greet("Olya") == {"result": "Hello, Olya!", "status": "success"}


def test_is_even_returns_packed_bool():
    assert is_even(7) == {"result": False, "status": "success"}