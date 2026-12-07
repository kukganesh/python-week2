from fastapi import FastAPI
from pydantic import BaseModel, Field

class ExpenseIn(BaseModel):
    item: str
    amount: float = Field(gt=0)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "hello"}

@app.get("/hello/{name}")
def read_name(name : str):
    return {"message": f"Hello {name}"}

@app.get("/add")
def add_numbers(a : int, b : int) :
    return {"result" : a + b}

@app.post("/expenses" , status_code=201)
def expense_add(expense : ExpenseIn) :
    return {"message" : "Expense added", "expenses" : expense  }
