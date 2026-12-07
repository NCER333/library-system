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



#duplicate registration should generate an error

def test_duplicate_err():
    client.post(
            "/auth/register",
            json={
                "name": "alessio",
                "email": "alessio@library.com",
                "password": "secretpassword123",
                "role": "member",
            },
        )
    res = client.post(
            "/auth/register",
            json={
                "name": "alessio",
                "email": "alessio@library.com",
                "password": "secretpassword123",
                "role": "member",
            },
        )
    assert res.status_code == 400

def test_wrong_password():
    client.post(
        "/auth/register",
        json={
            "name": "testuser",
            "email": "test@library.com",
            "password": "correct123",
            "role": "member",
        },
    )

    res = client.post(
        "/auth/login",
        json={
            "email": "test@library.com",
            "password": "wrong123",
        },
    )

    assert res.status_code == 401

def test_add_book_without_token():
    res = client.post(
        "/books",
        json={
            "title": "Clean",
            "author": "Robert",
            "isbn": "9780132350884",
            "publication_year": 2008,
        },
    )

    assert res.status_code == 401

def test_duplicate_isbn():
    # Register user
    client.post(
        "/auth/register",
        json={
            "name": "isbn_test",
            "email": "isbn_test@library.com",
            "password": "secretpassword123",
            "role": "librarian",
        },
    )

    #login
    login_res = client.post(
        "/auth/login",
        json={
            "email": "isbn_test@library.com",
            "password": "secretpassword123",
        },
    )

    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    book_data = {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "9780132350884",
        "publication_year": 2008,
    }

    #first book
    first_res = client.post("/books", json=book_data, headers=headers)
    assert first_res.status_code == 201

    # Same ISBN different title
    duplicate_data = {
        "title": "Another Book",
        "author": "Another Author",
        "isbn": "9780132350884",
        "publication_year": 2020,
    }

    second_res = client.post("/books", json=duplicate_data, headers=headers)

    assert second_res.status_code == 400 #COULD BE 409 FOR SEMANTIC
#TEST PASSATI AL MOMENTO