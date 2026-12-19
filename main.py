from fastapi import FastAPI, HTTPException, status, Depends
from pydantic import BaseModel, ConfigDict
from uuid import uuid4 
from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker, Session


DATABASE_URL = "postgresql+psycopg2://postgres:admin@127.0.0.1:15432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class CategoryORM(Base):
    __tablename__ = "categories"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid4()))
    name: Mapped[str]
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()


book = ""

class Category(BaseModel):
    model_config  = ConfigDict(from_attributes=True)

    name: str
    id: str

class CategoryCreate(BaseModel):
    name: str

class CategoryUpdate(BaseModel):
    name: str | None = None


@app.post("/categories")
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)):
    new_category = CategoryORM(name=payload.name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

@app.get("/categories", response_model=list[Category])
def get_category(db: Session = Depends(get_db)):
    all_categories = db.query(CategoryORM).all()
    return all_categories


@app.patch("/categories/{category_id}", response_model=Category)
def update_category(category_id: str, payload: CategoryUpdate, db: Session = Depends(get_db)):
    category = db.get(CategoryORM, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    if payload.name:
        category.name = payload.name 
    db.commit() 
    db.refresh(category)
    return category


@app.delete("/categories/{category_id}")
def delete_category(category_id: str, db: Session = Depends(get_db)):
    category = db.get(CategoryORM, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    db.delete(category)
    db.commit()
    return {"message": "Category deleted"}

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
