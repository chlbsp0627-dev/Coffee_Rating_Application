from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS coffee(
        id INTEGER PRIMARY KEY,
        name TEXT,
        votes INTEGER
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM coffee")
    count = cursor.fetchone()[0]

    if count == 0:
        coffee_items = [
            ("Cappuccino",0),
            ("Latte",0),
            ("Espresso",0),
            ("Cold Coffee",0)
        ]

        cursor.executemany(
            "INSERT INTO coffee(name,votes) VALUES (?,?)",
            coffee_items
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM coffee")
    coffees = cursor.fetchall()
    conn.close()

    return render_template("index.html", coffees=coffees)


@app.route("/vote/<int:id>", methods=["POST"])
def vote(id):
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id=?",
        (id,)
    )

    conn.commit()

    cursor.execute(
        "SELECT votes FROM coffee WHERE id=?",
        (id,)
    )

    votes = cursor.fetchone()[0]

    conn.close()

    return jsonify({"votes": votes})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
