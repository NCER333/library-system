import os

#i dati vengono isolati per il test 
os.environ["DATABASE_URL"] = "sqlite:///./test_lms.db" 

from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402

from app.database import Base, get_db  # noqa: E402
from app.main import app  # noqa: E402

SQLALCHEMY_TEST_URL = "sqlite:///./test_lms.db" 
engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def setup_module():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def teardown_module():
    Base.metadata.drop_all(bind=engine)


def test_register_and_login():
    res = client.post(
        "/auth/register",
        json={
            "name": "Sude Kalay",
            "email": "sude@library.com",
            "password": "secretpassword123",
            "role": "librarian",
        },
    )
    assert res.status_code == 201
    assert res.json()["email"] == "sude@library.com"

    login_res = client.post(
        "/auth/login",
        json={"email": "sude@library.com", "password": "secretpassword123"},
    )
    assert login_res.status_code == 200
    assert "access_token" in login_res.json()


def test_add_and_list_books():
    login_res = client.post(
        "/auth/login",
        json={"email": "sude@library.com", "password": "secretpassword123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    book_res = client.post(
        "/books",
        json={
            "title": "Clean Architecture",
            "author": "Robert C. Martin",
            "isbn": "9780134494166",
            "publication_year": 2017,
        },
        headers=headers,
    )
    assert book_res.status_code == 201
    assert book_res.json()["title"] == "Clean Architecture"

    list_res = client.get("/books?search=Clean")
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1
