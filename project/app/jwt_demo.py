import time
from datetime import datetime, timedelta, timezone

import jwt

SECRET_KEY = "my-homework-secret-key-at-least-32-chars"
ALGORITHM = "HS256"


def create_token(seconds: int, secret: str = SECRET_KEY) -> str:
    payload = {
        "exp": datetime.now(timezone.utc) + timedelta(seconds=seconds),
        "name": "Rostyslav Kachan",
        "age": 20,  # put your real age
        "favorite_city": "Lviv",  # put your real favorite city
    }
    return jwt.encode(payload, secret, algorithm=ALGORITHM)


def decode_token(token: str, secret: str = SECRET_KEY) -> dict:
    return jwt.decode(token, secret, algorithms=[ALGORITHM])


if __name__ == "__main__":
    # Task 1: valid for 1000 seconds, encode and decode
    token = create_token(1000)
    print("Task 1 token (paste it into jwt.io):")
    print(token)
    print("Decoded:", decode_token(token))

    # Task 3: valid for 10 seconds, wait 15 seconds, decoding must fail
    short_token = create_token(10)
    print("\nTask 3: waiting 15 seconds...")
    time.sleep(15)
    try:
        decode_token(short_token)
    except jwt.ExpiredSignatureError as error:
        print("Task 3 error:", type(error).__name__, "-", error)

    # Task 4: valid for 500 seconds, decode with the wrong secret
    token_500 = create_token(500)
    try:
        decode_token(token_500, secret="this-is-a-wrong-secret-key-123456789")
    except jwt.InvalidSignatureError as error:
        print("Task 4 error:", type(error).__name__, "-", error)