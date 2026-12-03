from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.book import Book
from app.schemas.book import BookCreate


def get_book_by_isbn(db: Session, isbn: str) -> Book | None:
    return db.query(Book).filter(Book.isbn == isbn).first()


def create_book(db: Session, book_in: BookCreate) -> Book:
    db_book = Book(
        title=book_in.title,
        author=book_in.author,
        isbn=book_in.isbn,
        publication_year=book_in.publication_year,
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def list_books(db: Session, search: str | None = None) -> list[Book]:
    query = db.query(Book)
    if search:
        pattern = f"%{search}%"
        query = query.filter(or_(Book.title.ilike(pattern), Book.author.ilike(pattern)))
    return query.all()
