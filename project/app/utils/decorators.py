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


def add_prefix(prefix):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return f"{prefix} {result}"

        return wrapper

    return decorator


@add_prefix("[INFO]")
def get_message():
    return "Application started"


@add_prefix("[ERROR]")
def get_error(code):
    return f"Failed with code {code}"


if __name__ == "__main__":
    print(get_message())
    print(get_error(404))
    print(add(2, 3))
    print(multiply(4, 6))
    print(greet("Olya"))
    print(is_even(7))
