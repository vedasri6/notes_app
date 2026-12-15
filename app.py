import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
DB_NAME = "notes.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT NOT NULL)")
    conn.commit()
    cur.close()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():
    init_db()
    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":
        note_text = request.form.get("note", "").strip()
        if note_text:
            cur.execute("INSERT INTO notes (text) VALUES (?)", (note_text,))
            conn.commit()
        cur.close()
        conn.close()
        return redirect("/")

    cur.execute("SELECT id, text FROM notes ORDER BY id DESC")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("index.html", notes=rows)


if __name__ == "__main__":
    app.run(debug=True)
