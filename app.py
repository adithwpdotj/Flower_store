import os
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database path using os.path for cross-platform compatibility
DB_PATH = os.path.join(os.path.dirname(__file__), 'flowers_store.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Home page - Display flowers as thumbnail cards
@app.route('/')
def index():
    conn = get_db_connection()
    flowers = conn.execute('SELECT f.*, c.name as category_name FROM Flowers f JOIN Categories c ON f.category_id = c.id').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers)

# Add Flower
@app.route('/add_flower', methods=['GET', 'POST'])
def add_flower():
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        category_id = request.form['category_id']
        conn = get_db_connection()
        conn.execute('INSERT INTO Flowers (name, price, category_id) VALUES (?, ?, ?)', (name, price, category_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('add_flower.html', categories=categories)

# Edit Flower
@app.route('/edit_flower/<int:id>', methods=['GET', 'POST'])
def edit_flower(id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM Flowers WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        price = request.form['price']
        category_id = request.form['category_id']
        conn.execute('UPDATE Flowers SET name = ?, price = ?, category_id = ? WHERE id = ?', (name, price, category_id, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('edit_flower.html', flower=flower, categories=categories)

# Delete Flower
@app.route('/delete_flower/<int:id>')
def delete_flower(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Flowers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# Categories page
@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('categories.html', categories=categories)

# Add Category
@app.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        conn = get_db_connection()
        conn.execute('INSERT INTO Categories (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
        return redirect(url_for('categories'))
    return render_template('add_category.html')

# Edit Category
@app.route('/edit_category/<int:id>', methods=['GET', 'POST'])
def edit_category(id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM Categories WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        conn.execute('UPDATE Categories SET name = ? WHERE id = ?', (name, id))
        conn.commit()
        conn.close()
        return redirect(url_for('categories'))
    conn.close()
    return render_template('edit_category.html', category=category)

# Delete Category
@app.route('/delete_category/<int:id>')
def delete_category(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Categories WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('categories'))

if __name__ == '__main__':
    app.run(debug=True)
