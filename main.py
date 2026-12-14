from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

book = ""


class BookSchema(BaseModel):
    book: str

@app.get("/book")
def get_book():
    return f"Любимая книга: {book}"

@app.post("/book")
def update_book(payload: BookSchema):
    global book
    book = payload.book
    return {"message": "Книга обновлена", "book": book}