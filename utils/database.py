import sqlite3

DB_NAME = "database/finance.db"

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        description TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_expense(date, category, amount, description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (date, category, amount, description)
        VALUES (?, ?, ?, ?)
    """, (date, category, amount, description))

    conn.commit()
    conn.close()
def get_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM expenses
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def delete_expense(expense_id):

    conn = sqlite3.connect(
        "database/finance.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )

    conn.commit()
    conn.close()


def update_expense(
    expense_id,
    category,
    amount,
    description
):

    conn = sqlite3.connect(
        "database/finance.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE expenses
        SET category=?,
            amount=?,
            description=?
        WHERE id=?
        """,
        (
            category,
            amount,
            description,
            expense_id
        )
    )

    conn.commit()
    conn.close()