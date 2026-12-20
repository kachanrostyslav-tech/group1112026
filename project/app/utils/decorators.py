def pack_result(func):
    def wrapper(*args):
        result = func(*args)
        return {"result": result, "status": "success"}

    return wrapper


@pack_result
def add(a, b):
    return a + b


@pack_result
def multiply(a, b):
    return a * b


@pack_result
def greet(name):
    return f"Hello, {name}!"


@pack_result
def is_even(n):
    return n % 2 == 0


if __name__ == "__main__":
    print(add(2, 3))
    print(multiply(4, 6))
    print(greet("Olya"))
    print(is_even(7))