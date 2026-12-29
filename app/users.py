import logging

from sqlalchemy.orm import Session

from app.auth import hash_password
from app.models import User

audit_log = logging.getLogger("audit")


def add_user(db: Session, admin: str, name: str, password: str) -> None:
    db.add(User(name=name, password_hash=hash_password(password)))
    db.commit()
    audit_log.info("user created by=%s user=%s", admin, name)
