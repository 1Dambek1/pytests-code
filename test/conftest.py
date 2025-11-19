import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import pytest
import pytest_asyncio as pytestAsync
import asyncio
from fastapi.testclient import TestClient
# from httpx import AsyncClient
from main import app, get_session, Base

from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column, DeclarativeBase, Session as S
engine = create_engine( "sqlite:///./test.db")
Session = sessionmaker(engine)


@pytest.fixture
def get_test_session():
 Base.metadata.create_all(engine)
 with Session() as s:
  yield s
  s.commit()

@pytestAsync.fixture
async def session(get_test_session):
 app.dependency_overrides[get_session] = lambda: get_test_session
 with TestClient(app = app) as c:
  yield c
 app.dependency_overrides.clear()
