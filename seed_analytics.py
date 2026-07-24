"""
Adds the historical sales/CRM tables the codelab loads for its
analytics finale: orders, order_items, and customer_allergen_data.
"""
import sqlite3
from seed import seed, DB


def seed_analytics(db_path=DB):
    seed(db_path)
    con = sqlite3.connect(db_path)
    con.executescript(
        """
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY, customer_id TEXT, order_date TEXT, store_id TEXT, total REAL
        );
        CREATE TABLE IF NOT EXISTS order_items (
            order_id TEXT, product_id TEXT, quantity INTEGER, price REAL
        );
        CREATE TABLE IF NOT EXISTS customer_allergen_data (
            customer_id TEXT, customer_name TEXT, allergen_name TEXT
        );
        """
    )
    orders = [
        ("O1", "C1", "2026-06-01", "ST1", 12.50),
        ("O2", "C2", "2026-06-02", "ST1", 8.00),
        ("O3", "C1", "2026-06-05", "ST2", 15.00),
        ("O4", "C3", "2026-06-06", "ST1", 9.50),
    ]
    order_items = [
        ("O1", "P1", 2, 6.25),
        ("O2", "P3", 1, 8.00),
        ("O3", "P1", 1, 6.25),
        ("O3", "P2", 1, 8.75),
        ("O4", "P3", 1, 9.50),
    ]
    customers = [
        ("C1", "Alice", "Dairy"),
        ("C2", "Bob", "Soy"),
        ("C3", "Carla", "Dairy"),
    ]
    con.executemany("INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?)", orders)
    con.executemany("INSERT INTO order_items VALUES (?,?,?,?)", order_items)
    con.executemany("INSERT OR IGNORE INTO customer_allergen_data VALUES (?,?,?)", customers)
    con.commit()
    con.close()
    print(f"Seeded analytics tables in {db_path}")


if __name__ == "__main__":
    seed_analytics()
