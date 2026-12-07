from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI(title="Student Grades and Books")

grades_db: list[dict] = []


class Grade(BaseModel):
    student_name: str = Field(min_length=2)
    subject: str = Field(min_length=1)
    score: int = Field(ge=0, le=100)


class Book(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    year: int
    genre: str = Field(min_length=1)


books = [
    {
        "id": 1,
        "title": "1984",
        "author": "George Orwell",
        "year": 1949,
        "genre": "Dystopian",
    },
    {
        "id": 2,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "year": 1925,
        "genre": "Classic",
    },
    {
        "id": 3,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "year": 1960,
        "genre": "Novel",
    },
    {
        "id": 4,
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "year": 1813,
        "genre": "Romance",
    },
    {
        "id": 5,
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "year": 1937,
        "genre": "Fantasy",
    },
]


@app.post("/grades", status_code=status.HTTP_201_CREATED)
def add_grade(grade: Grade):
    new_grade = {"id": len(grades_db) + 1, **grade.model_dump()}
    grades_db.append(new_grade)
    return new_grade


@app.get("/grades")
def get_grades(subject: str | None = Query(default=None)):
    if subject is None:
        return grades_db
    return [
        grade
        for grade in grades_db
        if grade["subject"].casefold() == subject.casefold()
    ]


@app.get("/grades/{grade_id}")
def get_grade(grade_id: int):
    for grade in grades_db:
        if grade["id"] == grade_id:
            return grade
    raise HTTPException(status_code=404, detail="Оценка не найдена")


@app.get("/books")
def get_books():
    return books


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")


@app.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(book: Book):
    new_book = {"id": max(item["id"] for item in books) + 1, **book.model_dump()}
    books.append(new_book)
    return new_book
