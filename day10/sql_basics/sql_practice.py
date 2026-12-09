# TODO (polish): rename id -> expense_id; fix "feild" and message typos; parse_amount once
# at top of update_expense; empty-item check in update; IntegrityError + finally conn.close()

import sqlite3
import sys

usage = f"py sql_practice.py + \n add <item> <amount(float and greater than zero))> \n update <id> <field1> <value1> <field2(optional)> <value2(optional) value should be a float and greater than zero> \n list <id(optional)> \n total \n delete <id>"

def add_expense(item, amount) :
    item = str(item).strip()
    if not item :
        sys.exit("Name of item should not be empty")
    cur.execute("INSERT INTO expenses (item, amount) VALUES (?, ?)", (item, amount))
    conn.commit()
    cur.execute("SELECT * FROM expenses")
    print(cur.fetchall())    

def list_expenses(id = None) :
    if id is None :
        cur.execute("SELECT * FROM expenses")
        print(cur.fetchall())
    else :
        cur.execute("SELECT * from expenses WHERE id = ?", (id,))
        rows = cur.fetchall()
        if rows :
            print(rows)
        else :
            sys.exit(f"Item with the id:{id} doesnt exist")

def total_amount() :
    cur.execute("SELECT SUM(amount) FROM expenses")
    result = cur.fetchall()[0]
    if result[0] != None :    
        print(result[0])
    else :
        print("No expenses are recorded")

def update_expense(id, feild1, value1, feild2 = None, value2 = None) :
    print("Updating : ", end=" ")
    list_expenses(id)
    if feild2 is None : 
        if feild1 == "item" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value1, id) )
            conn.commit()
        elif feild1 == "amount" :
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (parse_amount(value1), id))
            conn.commit()
        else :
            sys.exit(usage)
    else:
        if feild1 == "item" and feild2 == "amount" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value1, id) )
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (parse_amount(value2), id))
            conn.commit()
        elif feild2 == "item" and feild1 == "amount" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value2, id) )
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (parse_amount(value1), id))
            conn.commit()
        else :
            sys.exit(usage)
    print("Updated to :", end=" ")   
    list_expenses(id) 
        
def delete_expense(id) :
    print("deleting :", end=" ")
    list_expenses(id)
    cur.execute("DELETE from expenses WHERE id = ?", (id,))
    conn.commit()
    print("deleted successfully!!")

def parse_id(text):
    try:
        return int(text)
    except ValueError:
        sys.exit("id must be a whole number")

def parse_amount(text) :
    try:
        i = float(text)
        if not i > 0 :
            sys.exit("amount must be a greater than zero")
        return i
    except ValueError:
        sys.exit("amount must be positive number")

conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT NOT NULL,
        amount REAL NOT NULL CHECK (amount > 0)
    )
    
""")

if len(sys.argv) >= 2:
        if sys.argv[1] not in ["add", "list", "update", "delete", "total"] :
            sys.exit(usage)
        elif sys.argv[1] == "add" and len(sys.argv) == 4:
            add_expense(sys.argv[2], parse_amount(sys.argv[3]))
        elif sys.argv[1] == "list" and len(sys.argv) <= 3:
            if len(sys.argv) == 2 :
                list_expenses()
            elif len(sys.argv) == 3 :
                list_expenses(parse_id(sys.argv[2]))
        elif sys.argv[1] == "update" and len(sys.argv) in [5,7]:
            expense_id = parse_id(sys.argv[2])
            if  len(sys.argv) == 5 :
                update_expense(expense_id, sys.argv[3], sys.argv[4])
            elif len(sys.argv) == 7 :
                update_expense(expense_id, sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
        elif sys.argv[1] == "delete" and len(sys.argv) == 3:
            delete_expense(parse_id(sys.argv[2]))
        elif sys.argv[1] == "total" and len(sys.argv) == 2 :
            total_amount()
        else :
            sys.exit(usage)

else :
    sys.exit(usage)
