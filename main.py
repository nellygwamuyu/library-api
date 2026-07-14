from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import SQLModel, Session, select
from typing import List, Optional

from database.session import get_session, engine
from datetime import datetime
from models.book import Book, BookCreate, BookUpdate
from models.category import Category

SQLModel.metadata.create_all(engine)

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Welcome to the Library API"}


@app.post("/books", response_model=Book)
def create_book(book: BookCreate, session: Session = Depends(get_session)):
    db_book = Book(**book.dict())
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book


@app.get("/books", response_model=List[Book])
def list_books(session: Session = Depends(get_session)):
    return session.exec(select(Book)).all()


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int, session: Session = Depends(get_session)):
    book = session.get(Book, book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


@app.post("/categories", response_model=Category)
def create_category(
    name: str,
    session: Session = Depends(get_session)
):
    category = Category(name=name)

    session.add(category)
    session.commit()
    session.refresh(category)

    return category


@app.get("/books/search", response_model=List[Book])
def search_books(
    q: str,
    author: Optional[str] = None,
    title: Optional[str] = None,
    session: Session = Depends(get_session)
):
    query = select(Book)

    if author:
        query = query.where(Book.author.contains(author))

    if title:
        query = query.where(Book.title.contains(title))

    return session.exec(query).all()


@app.patch("/books/{book_id}", response_model=Book)
def update_book(
    book_id: int,
    book_update: BookUpdate,
    session: Session = Depends(get_session)
):
    book = session.get(Book, book_id)

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    update_data = book_update.dict(exclude_unset=True)

    for field, value in update_data.items():
        setattr(book, field, value)

    book.updated_at = datetime.utcnow()

    session.commit()
    session.refresh(book)

    return book
