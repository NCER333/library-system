from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.repositories import book_repo
from app.schemas.book import BookCreate, BookResponse
from app.services.auth_service import get_current_user

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def add_book(
    book_in: BookCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "librarian":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only librarians can add new books",
        )
    if book_repo.get_book_by_isbn(db, isbn=book_in.isbn):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="ISBN already exists"
        )
    return book_repo.create_book(db=db, book_in=book_in)


@router.get("", response_model=list[BookResponse])
def get_books(
    search: str | None = Query(default=None, description="Filter by title or author"),
    db: Session = Depends(get_db),
):
    return book_repo.list_books(db=db, search=search)
