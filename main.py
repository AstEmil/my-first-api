from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from uuid import uuid4 

app = FastAPI()

categories = []
book = ""

class Category(BaseModel):
    name: str
    id: str

class CategoryCreate(BaseModel):
    name: str

class CategoryUpdate(BaseModel):
    name: str | None = None


@app.post("/categories")
def create_category(payload: CategoryCreate):
    new_category = Category(id=str(uuid4()), name=payload.name)
    categories.append(new_category)
    return new_category

@app.get("/categories")
def get_category():
    return categories

@app.patch("/categories/{category_id}")
def update_category(category_id: str, payload: CategoryUpdate):
    for cat in categories:
        if cat.id == category_id:
            if payload.name:
                cat.name = payload.name 
            return cat 
    raise HTTPException(status_code=404, detail="Category not found")

@app.delete("/categories/{category_id}")
def delete_category(category_id: str):
    for cat in categories:
        if cat.id == category_id:
            categories.remove(cat)
            return 
    raise HTTPException(status_code=404, detail="Category not found")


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
