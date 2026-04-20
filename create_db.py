import sqlite3

# Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
''')

# Create Flowers table with Foreign Key
cursor.execute('''
CREATE TABLE IF NOT EXISTS Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
)
''')

# Insert sample data into Categories
categories_data = [
    ('Seasonal',),
    ('Indoor',),
    ('Outdoor',)
]

cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories_data)

# Get category IDs
cursor.execute('SELECT id, name FROM Categories')
categories = cursor.fetchall()
category_dict = {name: id for id, name in categories}

# Insert sample data into Flowers
flowers_data = [
    ('Rose', 10.99, category_dict['Seasonal']),
    ('Tulip', 8.50, category_dict['Seasonal']),
    ('Orchid', 15.00, category_dict['Indoor']),
    ('Sunflower', 5.99, category_dict['Outdoor']),
    ('Lily', 12.00, category_dict['Seasonal'])
]

cursor.executemany('INSERT INTO Flowers (name, price, category_id) VALUES (?, ?, ?)', flowers_data)

# Commit changes and close connection
conn.commit()
conn.close()

print("Database 'flowers_store.db' created successfully with tables and sample data.")