import csv
import sqlite3
from pathlib import Path

DB_NAME = "ecommerce.db"
CSV_FILES = {
    "categories": Path("categories.csv"),
    "users": Path("users.csv"),
    "products": Path("products.csv"),
    "orders": Path("orders.csv"),
    "order_items": Path("order_items.csv"),
}

CREATE_STATEMENTS = {
    "categories": """
        CREATE TABLE IF NOT EXISTS categories (
            category_id INTEGER PRIMARY KEY,
            category_name TEXT NOT NULL
        )
    """,
    "users": """
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """,
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            price REAL NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
        )
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            order_date DATETIME NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """,
}

INSERT_TEMPLATES = {
    "categories": "INSERT INTO categories (category_id, category_name) VALUES (?, ?)",
    "users": "INSERT INTO users (user_id, name, email) VALUES (?, ?, ?)",
    "products": "INSERT INTO products (product_id, product_name, category_id, price) VALUES (?, ?, ?, ?)",
    "orders": "INSERT INTO orders (order_id, user_id, order_date, status) VALUES (?, ?, ?, ?)",
    "order_items": "INSERT INTO order_items (item_id, order_id, product_id, quantity) VALUES (?, ?, ?, ?)",
}


def parse_row(table: str, row: dict):
    if table == "categories":
        return (int(row["category_id"]), row["category_name"])
    if table == "users":
        return (int(row["user_id"]), row["name"], row["email"])
    if table == "products":
        return (
            int(row["product_id"]),
            row["product_name"],
            int(row["category_id"]),
            float(row["price"]),
        )
    if table == "orders":
        return (
            int(row["order_id"]),
            int(row["user_id"]),
            row["order_date"],
            row["status"],
        )
    if table == "order_items":
        return (
            int(row["item_id"]),
            int(row["order_id"]),
            int(row["product_id"]),
            int(row["quantity"]),
        )
    raise ValueError(f"Unknown table {table}")


def load_csv_to_db(cursor: sqlite3.Cursor, table: str, csv_path: Path):
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with csv_path.open(newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        rows = [parse_row(table, row) for row in reader]

    if rows:
        cursor.executemany(INSERT_TEMPLATES[table], rows)


def main():
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()

        for ddl in CREATE_STATEMENTS.values():
            cursor.execute(ddl)

        # clear existing data to allow re-ingestion without duplicates
        cursor.execute("PRAGMA foreign_keys = OFF")
        for table in ("order_items", "orders", "products", "users", "categories"):
            cursor.execute(f"DELETE FROM {table}")
        cursor.execute("PRAGMA foreign_keys = ON")

        for table, csv_path in CSV_FILES.items():
            load_csv_to_db(cursor, table, csv_path)

        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
