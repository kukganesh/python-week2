# TODO:  float() for amount, IntegrityError, rowcount checks
import sqlite3
import sys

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
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (value1, id))
            conn.commit()
    else:
        if feild1 == "item" and feild2 == "amount" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value1, id) )
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (value2, id))
            conn.commit()
        elif feild2 == "item" and feild1 == "amount" :
            cur.execute("UPDATE expenses SET item = ? where id = ?", (value2, id) )
            cur.execute("UPDATE expenses SET amount = ? WHERE id = ?", (value1, id))
            conn.commit()
        

def delete_expense(id) :
    cur.execute("DELETE from expenses WHERE id = ?", (id,))
    conn.commit()


conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT NOT NULL,
        amount REAL NOT NULL CHECK (amount > 0)
    )
    
""")

if sys.argv[1] not in ["add", "list", "update", "delete", "total"] :
    sys.exit("Usage : py sql_practice,py <operation> <arguments>")
if len(sys.argv) >= 2 :
    if sys.argv[1] == "add" and len(sys.argv) == 4:
        add_expense(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "list" :
        if len(sys.argv) == 2 :
            list_expenses()
        elif len(sys.argv) == 3 :
            list_expenses(sys.argv[2])
    elif sys.argv[1] == "update" :
        if  len(sys.argv) == 5 :
            update_expense(sys.argv[2], sys.argv[3], sys.argv[4])
        elif len(sys.argv) == 7 :
            update_expense(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
    elif sys.argv[1] == "delete" and len(sys.argv) == 3:
        delete_expense(sys.argv[2])
    elif sys.argv[1] == "total" :
        total_amount()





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
