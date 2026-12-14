
from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.environ.get("DB_PATH", "data/users.db")


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        if count == 0:
            conn.executemany(
                "INSERT INTO users (name) VALUES (?)",
                [
                    ("Le Dinh Van Ron",),
                    ("Nguyen Van An",),
                    ("Tran Thi Binh",)
                ]
            )

        conn.commit()


@app.route("/")
def index():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        users = conn.execute(
            "SELECT id, name FROM users ORDER BY id"
        ).fetchall()

    return render_template("index.html", users=users)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
