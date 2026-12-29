import logging

import sentry_sdk
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import issue_token, matches, user_of
from app.models import Invoice, User
from app.settings import database, monitoring_dsn

sentry_sdk.init(dsn=monitoring_dsn())
audit_log = logging.getLogger("audit")
app = FastAPI()
signed_in = OAuth2PasswordBearer(tokenUrl="login")


class Login(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    password: str = Field(min_length=12, max_length=72)


class NewInvoice(BaseModel):
    number: str = Field(min_length=1, max_length=30)


@app.middleware("http")
async def https_only(request, call_next):
    if request.url.scheme != "https":
        raise HTTPException(403, "HTTPS is required")
    response = await call_next(request)
    response.headers["Strict-Transport-Security"] = "max-age=31536000"
    return response


@app.post("/login")
def login(body: Login, db: Session = Depends(database)):
    user = db.scalar(select(User).where(User.name == body.name))
    if user is None or not matches(body.password, user.password_hash):
        audit_log.warning("login refused user=%s", body.name)
        raise HTTPException(401)
    audit_log.info("login user=%s", user.name)
    return {"access_token": issue_token(user.name)}


@app.post("/invoices")
def create_invoice(body: NewInvoice, token: str = Depends(signed_in), db: Session = Depends(database)):
    name = user_of(token)
    with db.begin():
        db.add(Invoice(number=body.number, created_by=name))
    audit_log.info("invoice created user=%s invoice=%s", name, body.number)
    return {"number": body.number}
