from fastapi import FastAPI, HTTPException
import sqlite3, sys

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()
app = FastAPI()

usage = f"py sql_practice.py + \n add <item> <amount(float and greater than zero))> \n update <id> <field1> <value1> <field2(optional)> <value2(optional) value should be a float and greater than zero> \n list <id(optional)> \n total \n delete <id>"

cur.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT NOT NULL,
        amount REAL NOT NULL CHECK (amount > 0)
    )
    
""") 
conn.close()

@app.get("/expenses") 
def root() :
    conn = sqlite3.connect("expenses.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses")
    l = cur.fetchall()
    return {"Expenses" : l}

@app.get("/expenses/{id}")
def getById(id : int) :
    conn = sqlite3.connect("expenses.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses WHERE id = ?" , (id,))
    x = cur.fetchone()
    if x :
        return{"Expense" : x}
    else :
        raise HTTPException(status_code=404, detail="Expense not found")

@app.post("/expenses") 
def add(item : str, amount : float) :
    if not item.strip():
        raise HTTPException(status_code=400, detail="Item feild should not be empty")
    item = item.strip()
    if amount > 0:
        conn = sqlite3.connect("expenses.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO expenses (item, amount) VALUES (?, ?)", (item, amount))
        conn.commit()
        return {"id :" : cur.lastrowid, "item" : item, "amount" : amount}
    else :
        raise HTTPException(status_code=422, detail="amount should be greater than 0")

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id : int) :
    conn = sqlite3.connect("expenses.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
    deleted = cur.fetchall()
    if not deleted :
        raise HTTPException(status_code=404, detail="Expense not found")
    cur.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    return {"message" : "Expense deleted sucessfully", "deleted" : deleted}

@app.patch("/expenses/{expense_id}")
def update_expense(expense_id : int, item : str = None, amount : float = None) :
    
    if item is None and amount is None:
        raise HTTPException(status_code=400, detail="atleast one felid should be updated")
    if amount is not None and amount <= 0:
        raise HTTPException(status_code=400, detail="Amount should be greater than zero")
    if item is not None and not item.strip():
        raise HTTPException(status_code=400, detail="Item feild should not be empty")

    item = item.strip()
    conn = sqlite3.connect("expenses.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
    B_update = cur.fetchone()
    if not B_update :
            raise HTTPException(status_code=404, detail="Expense not found")
    if item is not None :
        cur.execute("UPDATE expenses SET item = ? where id = ?", (item, expense_id) )
    if amount is not None:
        cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (amount, expense_id))
    conn.commit()
    cur.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
    A_update = cur.fetchone()
    return {"Message" : "Updated successfully", "Before Update" : B_update, "After Update" : A_update}
    
        