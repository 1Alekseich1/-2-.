import os
from secrets import token_hex
import pytest
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session
from fastapi.testclient import TestClient
from app.db import get_db
from app.main import app
from app.models import User
from app.core.security import passwords, token
from app.routers.auth import attempts

load_dotenv()


@pytest.fixture(scope="session")
def engine():
    url = os.environ["TEST_DATABASE_URL"]
    assert make_url(url).database.endswith("_test")
    assert url != os.environ["DATABASE_URL"]
    return create_engine(url)


@pytest.fixture
def db(engine):
    with engine.connect() as c:
        transaction = c.begin()
        with Session(bind=c, join_transaction_mode="create_savepoint", expire_on_commit=False) as s:
            yield s
        transaction.rollback()


@pytest.fixture
def client(db):
    attempts.clear()
    app.dependency_overrides[get_db] = lambda: db
    try:
        with TestClient(app) as c:
            yield c
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def auth(db):
    result = []
    digest = passwords.hash(token_hex(15))
    for role in ("librarian", "member", "member"):
        user = User(email=token_hex(6)+"@example.org", role=role, password_hash=digest, active=True)
        db.add(user)
        db.flush()
        result.append({"Authorization": "Bearer "+token(user)})
    return result
