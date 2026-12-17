import os
import psycopg2
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )

def init_db():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS guests "
                    "(id SERIAL PRIMARY KEY, name TEXT NOT NULL)")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"].strip()
        if name:
            with get_conn() as conn, conn.cursor() as cur:
                cur.execute("INSERT INTO guests (name) VALUES (%s)", (name,))
        return redirect("/")
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT name FROM guests ORDER BY id DESC")
        names = [row[0] for row in cur.fetchall()]
    items = "".join(f"<li>{escape(n)}</li>" for n in names)
    return (f"<h1>Class Guestbook</h1>"
            f"<form method='post'><input name='name' placeholder='Your name'> "
            f"<button>Sign</button></form>"
            f"<p>Total signatures: {len(names)}</p><ul>{items}</ul>")

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
