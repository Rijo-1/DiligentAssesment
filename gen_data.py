import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

output_dir = Path('.')

categories = [
    (1, 'Electronics'),
    (2, 'Apparel'),
    (3, 'Home & Kitchen'),
    (4, 'Books'),
    (5, 'Sports & Outdoors'),
]

category_product_bases = {
    1: ['Smartphone', 'Laptop', 'Tablet', 'Camera', 'Headphones', 'Drone'],
    2: ['T-Shirt', 'Jeans', 'Sneakers', 'Jacket', 'Hat', 'Dress'],
    3: ['Blender', 'Cookware Set', 'Vacuum', 'Air Fryer', 'Coffee Maker', 'Microwave'],
    4: ['Novel', 'Cookbook', 'Biography', 'Mystery', 'Sci-Fi', 'Fantasy'],
    5: ['Tent', 'Yoga Mat', 'Dumbbells', 'Bicycle Helmet', 'Backpack', 'Running Shoes'],
}

first_names = [
    'Alex', 'Jordan', 'Taylor', 'Morgan', 'Casey', 'Riley', 'Jamie', 'Devin', 'Quinn', 'Harper',
    'Sam', 'Rory', 'Phoenix', 'Dana', 'Skyler', 'Rowan', 'Blake', 'Emerson', 'Arden', 'Dallas',
    'Shawn', 'Cameron', 'Elliot', 'Hayden', 'Jesse', 'Logan', 'Micah', 'Noel', 'Parker', 'Reese',
]
last_names = [
    'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez',
    'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor',
    'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez',
    'Clark', 'Ramirez', 'Lewis', 'Robinson',
]

statuses = ['Shipped', 'Pending', 'Cancelled']

# categories.csv
with (output_dir / 'categories.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['category_id', 'category_name'])
    writer.writerows(categories)

# users.csv
users = []
user_count = 50
name_pairs = []
for i in range(user_count):
    first = random.choice(first_names)
    last = random.choice(last_names)
    full_name = f"{first} {last}"
    email = f"{first.lower()}.{last.lower()}{i+1}@example.com"
    users.append((i + 1, full_name, email))

with (output_dir / 'users.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['user_id', 'name', 'email'])
    writer.writerows(users)

# products.csv
products = []
product_count = 100
for i in range(product_count):
    category_id = categories[i % len(categories)][0]
    base_name = random.choice(category_product_bases[category_id])
    product_name = f"{base_name} {i + 1:03d}"
    price = round(random.uniform(5, 500), 2)
    products.append((i + 1, product_name, category_id, f"{price:.2f}"))

with (output_dir / 'products.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['product_id', 'product_name', 'category_id', 'price'])
    writer.writerows(products)

# orders.csv
orders = []
order_count = 200
start_date = datetime(2024, 1, 1)
for i in range(order_count):
    user_id = random.randint(1, user_count)
    delta_days = random.randint(0, 365)
    order_date = start_date + timedelta(days=delta_days, hours=random.randint(0, 23), minutes=random.randint(0, 59))
    status = random.choices(statuses, weights=[0.7, 0.2, 0.1], k=1)[0]
    orders.append((i + 1, user_id, order_date.isoformat(timespec='minutes'), status))

with (output_dir / 'orders.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['order_id', 'user_id', 'order_date', 'status'])
    writer.writerows(orders)

# order_items.csv
order_items = []
order_item_count = 500
for i in range(order_item_count):
    order_id = random.randint(1, order_count)
    product_id = random.randint(1, product_count)
    quantity = random.randint(1, 5)
    order_items.append((i + 1, order_id, product_id, quantity))

with (output_dir / 'order_items.csv').open('w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['item_id', 'order_id', 'product_id', 'quantity'])
    writer.writerows(order_items)

print('Datasets generated in current directory.')
