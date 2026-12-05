from pydantic import BaseModel, ConfigDict


class BookCreate(BaseModel):
    title: str
    author: str
    isbn: str
    publication_year: int | None = None


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    isbn: str
    publication_year: int | None = None

    model_config = ConfigDict(from_attributes=True)
