import sqlite3
from pathlib import Path

def create_database():
    Path("data").mkdir(exist_ok=True)
    conn = sqlite3.connect("data/company.db")
    cursor = conn.cursor()

    cursor.executescript("""
    DROP TABLE IF EXISTS customers;
    DROP TABLE IF EXISTS orders;

    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        tier TEXT NOT NULL
    );

    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product_name TEXT NOT NULL,
        amount REAL NOT NULL,
        status TEXT NOT NULL,
        order_date TEXT NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );

    INSERT INTO customers VALUES
        (1, 'Rahul Menon', 'rahul@gmail.com', 'VIP'),
        (2, 'Sneha Nair', 'sneha@gmail.com', 'Standard'),
        (3, 'Arjun Das', 'arjun@gmail.com', 'Premium');

    INSERT INTO orders VALUES
        (101, 1, 'Mechanical Keyboard', 4500.0, 'Delivered', '2026-12-20'),
        (102, 1, '4K Gaming Monitor', 32000.0, 'Shipped', '2026-12-28'),
        (103, 2, 'Wireless Mouse', 1500.0, 'Processing', '2026-12-29'),
        (104, 3, 'USB-C Hub', 2800.0, 'Cancelled', '2026-12-25');
    """)
    conn.commit()
    conn.close()
    print("✅ Database created successfully!")

if __name__ == "__main__":
    create_database()
