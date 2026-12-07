from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

class ExpenseIn(BaseModel):
    item: str
    amount: float = Field(gt=0)

expense_list = {}

app = FastAPI()
next_id = 1

@app.get("/expenses")
def root():
    if len(expense_list) == 0 :
        return {"message" : "List is empty"}
    return {"Expenses_List": expense_list}

@app.get("/expenses/{expense_id}")
def give_expense(expense_id : int) :
    if expense_id not in expense_list :
        raise HTTPException(status_code=404, detail="Expense not found")
    return {f"Expense with id : {expense_id}" : expense_list[expense_id]}

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id : int) :
    if expense_id not in expense_list :
        raise HTTPException(status_code=404, detail="Expense not found")
    deleted = expense_list.pop(expense_id)
    return {"message" : "Expense deleted sucessfully", "deleted expense" : deleted}

@app.post("/expenses" , status_code=201)
def expense_add(expense : ExpenseIn) :
    global next_id
    expense_list[next_id] = expense
    new_id = next_id
    next_id += 1
   
    #return expense_list[next_id]
    return {"message" : "Expense added","id" : new_id  , "expenses" : expense  }

@app.patch("/expenses/{expense_id}") 
def update_expense(expense_id : int, item : str = None, amount : float = None ) : 
    if expense_id not in expense_list :
        raise HTTPException(status_code=404, detail="Expense not found")
    if amount is not None and amount <= 0 :
        raise HTTPException(status_code=422, detail="amount should be greater than 0")
    if item is not None :
        expense_list[expense_id].item = item
    if amount is not None :
        expense_list[expense_id].amount = amount

    return {"updated list" : expense_list}