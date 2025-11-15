from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from datetime import date
import config



app = Flask(__name__)
app.secret_key = 'dev-secret-key'  # change for production

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Suggu@mysql5',
            database='webitems'
        )
        return conn
    except Error as e:
        print('DB connection error:', e)
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_item():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        item_type = request.form.get('item_type')
        location = request.form.get('location')
        contact = request.form.get('contact')
        date_reported = request.form.get('date_reported') or date.today().isoformat()

        conn = get_db_connection()
        if not conn:
            flash('Database connection failed. Check config.', 'danger')
            return redirect(url_for('add_item'))
        cur = conn.cursor()
        cur.execute("""INSERT INTO items (title, description, item_type, location, contact, date_reported)
                       VALUES (%s,%s,%s,%s,%s,%s)""", 
                    (title, description, item_type, location, contact, date_reported))
        conn.commit()
        cur.close()
        conn.close()
        flash('Item added successfully!', 'success')
        return redirect(url_for('list_items'))
    return render_template('add_item.html')

@app.route('/list')
def list_items():
    conn = get_db_connection()
    conn.autocommit = True
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM items WHERE status='open' ORDER BY date_reported DESC")
    items = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('list_items.html', items=items)

@app.route('/item/<int:item_id>')
def view_item(item_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM items WHERE id=%s", (item_id,))
    item = cur.fetchone()
    cur.close()
    conn.close()
    if not item:
        flash('Item not found.', 'warning')
        return redirect(url_for('list_items'))
    return render_template('view_item.html', item=item)

@app.route('/claim/<int:item_id>', methods=['POST'])
def claim_item(item_id):
    # mark as resolved
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE items SET status='resolved' WHERE id=%s", (item_id,))
    conn.commit()
    cur.close()
    conn.close()
    flash('Item marked as resolved.', 'success')
    return redirect(url_for('list_items'))

@app.route('/admin')
def admin():
    # show all items including resolved
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM items ORDER BY date_reported DESC")
    items = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('admin.html', items=items)

if __name__ == '__main__':
    app.run(debug=True)

@app.route('/admin_form')
def admin_form():
    return render_template("admin_form.html")

