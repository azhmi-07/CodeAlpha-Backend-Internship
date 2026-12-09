from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

def db():
    c = sqlite3.connect('restaurant.db')
    c.execute("CREATE TABLE IF NOT EXISTS menu (id INTEGER PRIMARY KEY, name TEXT, price REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, item TEXT, qty INTEGER, table_no INTEGER, status TEXT)")
    return c

HTML = """
<!DOCTYPE html>
<html><head><title>Restaurant Management</title>
<style>
body{font-family:Arial;background:#fff3e0;text-align:center}
.box{background:white;width:600px;margin:20px auto;padding:20px;border-radius:12px;box-shadow:0 0 10px #aaa}
input{padding:10px;margin:5px;width:80%;border-radius:8px;border:1px solid #ccc}
button{padding:10px 20px;background:#ff5722;color:white;border:none;border-radius:8px;cursor:pointer}
table{width:100%;border-collapse:collapse;margin-top:15px}
td,th{border:1px solid #ddd;padding:8px}
</style></head>
<body>
<div class="box"><h1>🍽️ CodeAlpha Restaurant</h1>
<h3>Add Menu Item</h3>
<form method="POST" action="/add_menu">
<input name="name" placeholder="Food Name (e.g. Biryani)" required>
<input name="price" type="number" placeholder="Price" required>
<button>Add to Menu</button>
</form>
<h3>Menu</h3>
<table><tr><th>Item</th><th>Price</th></tr>
{% for m in menu %}<tr><td>{{m[1]}}</td><td>Rs.{{m[2]}}</td></tr>{% endfor %}
</table>
<h3>Place Order</h3>
<form method="POST" action="/order">
<input name="item" placeholder="Food Name" required>
<input name="qty" type="number" placeholder="Qty" required>
<input name="table_no" type="number" placeholder="Table No" required>
<button>Place Order</button>
</form>
<h3>Orders</h3>
<table><tr><th>Item</th><th>Qty</th><th>Table</th><th>Status</th></tr>
{% for o in orders %}<tr><td>{{o[1]}}</td><td>{{o[2]}}</td><td>{{o[3]}}</td><td>{{o[4]}}</td></tr>{% endfor %}
</table>
</div></body></html>
"""

@app.route('/')
def home():
    c = db()
    menu = c.execute("SELECT * FROM menu").fetchall()
    orders = c.execute("SELECT * FROM orders").fetchall()
    c.close()
    return render_template_string(HTML, menu=menu, orders=orders)

@app.route('/add_menu', methods=['POST'])
def add_menu():
    c = db()
    c.execute("INSERT INTO menu (name,price) VALUES (?,?)", (request.form['name'], request.form['price']))
    c.commit(); c.close()
    return redirect('/')

@app.route('/order', methods=['POST'])
def order():
    c = db()
    c.execute("INSERT INTO orders (item,qty,table_no,status) VALUES (?,?,?,'Pending')", (request.form['item'], request.form['qty'], request.form['table_no']))
    c.commit(); c.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5003)