import sqlite3 

def db():

    conn = sqlite3.connect('receipts.db')

    cursor = conn.cursor()

    query = """CREATE TABLE IF NOT EXISTS receipts(id INTEGER PRIMARY KEY,
     merchant TEXT,
     date TEXT,
     total_amount REAL
     )"""
    cursor.execute(query)

    conn.commit()

    res = cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

    print(f"Tables in the database: {res.fetchone()}")

    conn.close()


def add_receipt(merchant, date, amount):
    conn = sqlite3.connect('receipts.db')

    cursor = conn.cursor()

    insert_query = """ INSERT INTO receipts (merchant,date,total_amount) VALUES (?,?,?)"""

    cursor.execute(insert_query, (merchant,date,amount))

    conn.commit()
    conn.close()

def select_receipts():
    conn = sqlite3.connect('receipts.db')

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM receipts")

    output = cursor.fetchall()

    conn.close()
    return output 


if __name__ == "__main__":
    db()
    print("Database and table created successfully.")