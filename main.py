from fastapi import FastAPI, HTTPException

app = FastAPI()

grades_db = []

books = [
    {
        "id": 1,
        "title": "1984",
        "author": "George Orwell",
        "year": 1949,
        "genre": "Dystopian"
    },
    {
        "id": 2,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "year": 1925,
        "genre": "Classic"
    },
    {
        "id": 3,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "year": 1960,
        "genre": "Novel"
    },
    {
        "id": 4,
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "year": 1813,
        "genre": "Romance"
    },
    {
        "id": 5,
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "year": 1937,
        "genre": "Fantasy"
    }
]


@app.get("/")
def home():
    return {"message": "Student Grades and Books"}


@app.get("/grades")
def get_grades(subject: str = None):
    if subject is None:
        return grades_db

    return [
        grade for grade in grades_db
        if grade["subject"].lower() == subject.lower()
    ]


@app.post("/grades", status_code=201)
def add_grade(grade: dict):
    if "score" not in grade or "student_name" not in grade or "subject" not in grade:
        raise HTTPException(400, "Заполните все поля")

    if not isinstance(grade["score"], int):
        raise HTTPException(400, "Оценка должна быть числом")

    if grade["score"] < 0 or grade["score"] > 100:
        raise HTTPException(400, "Оценка должна быть от 0 до 100")

    grade["id"] = len(grades_db) + 1
    grades_db.append(grade)
    return grade


@app.get("/grades/{grade_id}")
def get_grade(grade_id: int):
    for grade in grades_db:
        if grade["id"] == grade_id:
            return grade

    raise HTTPException(404, "Оценка не найдена")


@app.get("/books")
def get_books():
    return books


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(404, "Книга не найдена")


@app.post("/books", status_code=201)
def add_book(book: dict):
    book["id"] = len(books) + 1
    books.append(book)
    return book
