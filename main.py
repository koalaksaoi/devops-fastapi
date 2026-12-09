from itertools import count

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Student Grades and Books")


class Grade(BaseModel):
    student_name: str = Field(min_length=2)
    subject: str = Field(min_length=1)
    score: int = Field(strict=True, ge=0, le=100)


class Book(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    year: int
    genre: str = Field(min_length=1)


grades_db: dict[int, dict] = {}
books = {
    1: {"id": 1, "title": "1984", "author": "George Orwell",
        "year": 1949, "genre": "Dystopian"},
    2: {"id": 2, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald",
        "year": 1925, "genre": "Classic"},
    3: {"id": 3, "title": "To Kill a Mockingbird", "author": "Harper Lee",
        "year": 1960, "genre": "Novel"},
    4: {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen",
        "year": 1813, "genre": "Romance"},
    5: {"id": 5, "title": "The Hobbit", "author": "J.R.R. Tolkien",
        "year": 1937, "genre": "Fantasy"},
}

# Счётчики не выдают повторно ID удалённых записей.
grade_ids = count(1)
book_ids = count(max(books) + 1)


@app.get("/")
async def home():
    return {"message": "Student Grades and Books"}


@app.get("/grades")
async def get_grades(subject: str | None = None):
    if subject is None:
        return list(grades_db.values())

    return [
        grade for grade in grades_db.values()
        if grade["subject"].casefold() == subject.casefold()
    ]


@app.get("/grades/{grade_id}")
async def get_grade(grade_id: int):
    grade = grades_db.get(grade_id)
    if grade is None:
        raise HTTPException(status_code=404, detail="Оценка не найдена")
    return grade


@app.post("/grades", status_code=status.HTTP_201_CREATED)
async def add_grade(grade: Grade):
    grade_id = next(grade_ids)
    new_grade = {"id": grade_id, **grade.model_dump()}
    grades_db[grade_id] = new_grade
    return new_grade


@app.put("/grades/{grade_id}")
async def update_grade(grade_id: int, grade: Grade):
    if grade_id not in grades_db:
        raise HTTPException(status_code=404, detail="Оценка не найдена")

    updated_grade = {"id": grade_id, **grade.model_dump()}
    grades_db[grade_id] = updated_grade
    return updated_grade


@app.delete("/grades/{grade_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_grade(grade_id: int):
    if grades_db.pop(grade_id, None) is None:
        raise HTTPException(status_code=404, detail="Оценка не найдена")


@app.get("/books")
async def get_books(genre: str | None = None):
    if genre is None:
        return list(books.values())

    return [
        book for book in books.values()
        if book["genre"].casefold() == genre.casefold()
    ]


@app.get("/books/{book_id}")
async def get_book(book_id: int):
    book = books.get(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return book


@app.post("/books", status_code=status.HTTP_201_CREATED)
async def add_book(book: Book):
    book_id = next(book_ids)
    new_book = {"id": book_id, **book.model_dump()}
    books[book_id] = new_book
    return new_book


@app.put("/books/{book_id}")
async def update_book(book_id: int, book: Book):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Книга не найдена")

    updated_book = {"id": book_id, **book.model_dump()}
    books[book_id] = updated_book
    return updated_book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int):
    if books.pop(book_id, None) is None:
        raise HTTPException(status_code=404, detail="Книга не найдена")
