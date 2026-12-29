import functools
import json

import boto3
from sqlalchemy import create_engine
from sqlalchemy.orm import Session


@functools.cache
def _stored() -> dict:
    client = boto3.client("secretsmanager")
    return json.loads(client.get_secret_value(SecretId="payments-api")["SecretString"])


def signing_key() -> str:
    return _stored()["signing_key"]


def monitoring_dsn() -> str:
    return _stored()["monitoring_dsn"]


@functools.cache
def _engine():
    return create_engine(_stored()["database_url"], connect_args={"sslmode": "require"})


def database():
    with Session(_engine()) as session:
        yield session
