# TODO:
# 1. One if/elif chain, each branch checks its own argument count, one final else: sys.exit(usage)
# 2. update: check len(sys.argv) BEFORE reading sys.argv[2]; keep the result of parse_id()
# 3. update with an unknown field -> print usage
# 4. "No expense with id X" for list, update (SELECT first) and delete (cur.rowcount)
# 5. add: reject an empty or whitespace-only item
# 6. catch sqlite3.IntegrityError; call conn.close() at the end
# 7. rename id -> expense_id (id shadows a built-in)
# 8. fix messages: "amount must be a number", "greater than zero" typo, `!= None` -> `is not None`

import sqlite3
import sys

usage = f"py sql_practice.py + \n add <item> <amount> \n update <id> <field1> <value1> <field2(optional)> <value2(optional)> \n list <id(optional)> \n total \n delete <id>"

def add_expense(item, amount) :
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
        print(cur.fetchall())

def total_amount() :
    cur.execute("SELECT SUM(amount) FROM expenses")
    result = cur.fetchall()[0]
    if result[0] != None :    
        print(result[0])
    else :
        print("No expenses are recorded")

def update_expense(id, feild1, value1, feild2 = None, value2 = None) :
    if feild2 is None : 
        if feild1 == "item" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value1, id) )
            conn.commit()
        elif feild1 == "amount" :
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (parse_amount(value1), id))
            conn.commit()
    else:
        if feild1 == "item" and feild2 == "amount" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value1, id) )
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (parse_amount(value2), id))
            conn.commit()
        elif feild2 == "item" and feild1 == "amount" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value2, id) )
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (parse_amount(value1), id))
            conn.commit()
        
def delete_expense(id) :
    cur.execute("DELETE from expenses WHERE id = ?", (id,))
    conn.commit()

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
        sys.exit("amount must be a natural number")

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
    if len(sys.argv) >= 2 :
        if sys.argv[1] == "add" and len(sys.argv) == 4:
            add_expense(sys.argv[2], parse_amount(sys.argv[3]))
        elif sys.argv[1] == "list" :
            if len(sys.argv) == 2 :
                list_expenses()
            elif len(sys.argv) == 3 :
                list_expenses(parse_id(sys.argv[2]))
        elif sys.argv[1] == "update" :
            parse_id(sys.argv[2])
            if  len(sys.argv) == 5 :
                update_expense(sys.argv[2], sys.argv[3], sys.argv[4])
            elif len(sys.argv) == 7 :
                update_expense(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
        elif sys.argv[1] == "delete" and len(sys.argv) == 3:
            delete_expense(parse_id(sys.argv[2]))
        elif sys.argv[1] == "total" :
            total_amount()
else :
    sys.exit(usage)





'''cur.execute("INSERT INTO expenses (item, amount) VALUES (?, ?)", ("tea", 20.5))
cur.execute("INSERT INTO expenses (item, amount) VALUES (?, ?)",("coffee", 100))
cur.execute("INSERT INTO expenses (item, amount) VALUES (?, ?)", ("biryani", 2000))
cur.execute("UPDATE expenses SET amount = ? where ID = ?", (sys.argv[1],sys.argv[2]) )
cur.execute("SELECT * FROM expenses WHERE amount > 100 ORDER BY amount DESC LIMIT 2")
#cur.execute("DROP TABLE expenses")
print(cur.fetchall())
cur.execute("DELETE from expenses WHERE id = 1")
cur.execute("SELECT * FROM expenses")
print(cur.fetchall())
conn.commit()'''
