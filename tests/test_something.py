import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app, get_db
from app.models import Base

TEST_DB_URL = "sqlite+pysqlite:///memory"
engine = create_engine(TEST_DB_URL,connect_args={"check_same_thread": False}, poolclass=StaticPool,)

TestingSessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
Base.metadata.create_all(bind=engine)

@pytest.fixture
def client():
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
            db.commit()
        except:
            db.rollback()
            raise
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c


def create_customer(client, name = "Nathan", email = "test1@gmail.com", customer_since = 2008):
    r = client.post("/api/customers", json = {"name":name. "email":email, "customer_since":customer_since})
    assert r.status_code == 201, r.text
    return r.json()

def test_customer_not_found(client):
    r.client.get("api/users/99999999")
    assert r.status_code == 404

def test_customer_bad_name(client, name = "", email = "test1@gmail.com", customer_since = 2008 ):
    r = client.post("/api/customers", json = {"name":name. "email":email, "customer_since":customer_since})
    assert r.status_code = 422

def test_customer_bad_email(client, name = "Nathan", email = "test1", customer_since = 2008 ):
    r = client.post("/api/customers", json = {"name":name. "email":email, "customer_since":customer_since})
    assert r.status_code = 422

def test_customer_bad_customer_since(client, name = "Nathan", email = "test1@gmail.com", customer_since = 1999):
    r = client.post("/api/customers", json = {"name":name. "email":email, "customer_since":customer_since})
    assert r.status_code = 422