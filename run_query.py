import sqlite3

conn = sqlite3.connect('ecommerce.db')
cur = conn.cursor()
query = """
SELECT
    u.name AS customer_name,
    ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
FROM users AS u
JOIN orders AS o
    ON o.user_id = u.user_id
JOIN order_items AS oi
    ON oi.order_id = o.order_id
JOIN products AS p
    ON p.product_id = oi.product_id
WHERE o.status = 'Shipped'
GROUP BY u.name
ORDER BY total_revenue DESC
LIMIT 5;
"""
cur.execute(query)
rows = cur.fetchall()
for name, revenue in rows:
    print(f"{name}|{revenue}")
conn.close()
