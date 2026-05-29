
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('coffee.db')
    c = conn.cursor()

    c.execute('''
    CREATE TABLE IF NOT EXISTS coffees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        votes INTEGER
    )
    ''')

    coffees = [
        ('Espresso', 0),
        ('Latte', 0),
        ('Cappuccino', 0),
        ('Mocha', 0)
    ]

    c.execute("SELECT COUNT(*) FROM coffees")
    count = c.fetchone()[0]

    if count == 0:
        c.executemany("INSERT INTO coffees (name, votes) VALUES (?, ?)", coffees)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect('coffee.db')
    c = conn.cursor()

    c.execute("SELECT * FROM coffees")
    coffees = c.fetchall()

    conn.close()

    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):
    conn = sqlite3.connect('coffee.db')
    c = conn.cursor()

    c.execute("UPDATE coffees SET votes = votes + 1 WHERE id = ?", (coffee_id,))

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
