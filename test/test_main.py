import pytest

@pytest.mark.asyncio
async def test_create_db(session):
 data = session.get("/")
 assert data.status_code == 200

@pytest.mark.asyncio
async def test_create(session):
 data = session.post("/", params = {"username":"test"})
 assert data.status_code == 200

@pytest.mark.asyncio
async def test_main(session):
 data = session.get("/users")
 if not data:
  assert 0==1
 data = data.json()
 assert data[0]["username"] == "test"
