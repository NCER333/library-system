from fastapi import FastAPI

from app.database import Base, engine
from app.models import book, loan, user  # noqa: F401
from app.routers import auth, books

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management System",
    description="API for managing books and library loans",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(books.router)


@app.get("/")
def root():
    return {"message": "Library Management System API"}
