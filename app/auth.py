from datetime import UTC, datetime, timedelta

import bcrypt
import jwt

from app.settings import signing_key

TOKEN_LIFETIME = timedelta(minutes=15)


def hash_password(plain: str) -> bytes:
    return bcrypt.hashpw(plain.encode(), bcrypt.gensalt())


def matches(plain: str, stored: bytes) -> bool:
    return bcrypt.checkpw(plain.encode(), stored)


def issue_token(name: str) -> str:
    return jwt.encode({"sub": name, "exp": datetime.now(UTC) + TOKEN_LIFETIME}, signing_key(), algorithm="HS256")


def user_of(token: str) -> str:
    return jwt.decode(token, signing_key(), algorithms=["HS256"], options={"require": ["exp"]})["sub"]
