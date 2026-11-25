import os
import time

import psycopg2
from flask import Flask, redirect, render_template, request

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        dbname=os.environ.get("DB_NAME", "notes"),
        user=os.environ.get("DB_USER", "notes"),
        password=os.environ["DB_PASSWORD"],
        connect_timeout=3,
    )


def init_db():
    # при старте база может быть еще не готова, поэтому пробуем несколько раз
    for _ in range(20):
        try:
            conn = get_conn()
            break
        except psycopg2.OperationalError:
            print("база не отвечает, жду 2 сек")
            time.sleep(2)
    else:
        raise SystemExit("не удалось подключиться к базе")

    with conn, conn.cursor() as cur:
        cur.execute(
            "CREATE TABLE IF NOT EXISTS notes ("
            "id SERIAL PRIMARY KEY, "
            "text TEXT NOT NULL, "
            "created TIMESTAMP DEFAULT now())"
        )
    conn.close()


@app.route("/")
def index():
    conn = get_conn()
    with conn, conn.cursor() as cur:
        cur.execute("SELECT id, text, created FROM notes ORDER BY id DESC")
        notes = cur.fetchall()
    conn.close()
    return render_template("index.html", notes=notes)


@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("text", "").strip()
    if text:
        conn = get_conn()
        with conn, conn.cursor() as cur:
            cur.execute("INSERT INTO notes (text) VALUES (%s)", (text,))
        conn.close()
    return redirect("/")


@app.route("/delete/<int:note_id>", methods=["POST"])
def delete(note_id):
    conn = get_conn()
    with conn, conn.cursor() as cur:
        cur.execute("DELETE FROM notes WHERE id = %s", (note_id,))
    conn.close()
    return redirect("/")


@app.route("/health")
def health():
    return "ok"


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
