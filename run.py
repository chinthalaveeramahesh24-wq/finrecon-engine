import csv
import sqlite3

# 1. Open (or auto-create) a single database file named finrecon.db
conn = sqlite3.connect("finrecon.db")
cursor = conn.cursor()

# 2. Read schema.sql and build the empty tables
with open("schema.sql", "r", encoding="utf-8") as f:
    cursor.executescript(f.read())

# Wipe old test rows so running this script twice stays clean
cursor.execute("DELETE FROM orders")
cursor.execute("DELETE FROM bank")

# 3. Copy rows from orders.csv into the orders table
with open("orders.csv", "r", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        cursor.execute(
            "INSERT INTO orders (order_id, amount) VALUES (?, ?)",
            (row["order_id"], int(row["amount"]))
        )

# 4. Copy rows from bank.csv into the bank table
with open("bank.csv", "r", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        cursor.execute(
            "INSERT INTO bank (order_id, paid_amount) VALUES (?, ?)",
            (row["order_id"], int(row["paid_amount"]))
        )

conn.commit()

# 5a. Check every order against ALL matching bank rows (fetchall catches duplicates)
orders = cursor.execute("SELECT order_id, amount FROM orders").fetchall()

for order_id, expected_amount in orders:
    matches = cursor.execute(
        "SELECT paid_amount FROM bank WHERE order_id = ?",
        (order_id,)
    ).fetchall()

    if len(matches) == 0:
        print(f"{order_id}: MISSING in bank (expected {expected_amount})")
    elif len(matches) > 1:
        print(f"{order_id}: MULTIPLE/DUPLICATE in bank ({len(matches)} rows found)")
    elif matches[0][0] != expected_amount:
        print(f"{order_id}: SHORT/MISMATCH (expected {expected_amount}, got {matches[0][0]})")
    else:
        print(f"{order_id}: MATCH ({expected_amount})")

# 5b. Check the reverse: bank rows that have NO matching order
bank_rows = cursor.execute("SELECT order_id, paid_amount FROM bank").fetchall()

for bank_order_id, paid_amount in bank_rows:
    order_row = cursor.execute(
        "SELECT amount FROM orders WHERE order_id = ?",
        (bank_order_id,)
    ).fetchone()

    if order_row is None:
        print(f"{bank_order_id}: ORPHAN bank credit (received {paid_amount}, no order found)")