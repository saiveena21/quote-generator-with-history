from flask import Flask, render_template
import requests
import sqlite3
import random

app = Flask(__name__)

backup_quotes = [
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("The best way to predict the future is to create it.", "Peter Drucker"),
    ("Do something today that your future self will thank you for.", "Unknown")
]

def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    """)

    conn.commit()
    conn.close()

@app.route("/")
def home():
    try:
        url = "https://zenquotes.io/api/random"
        response = requests.get(url, timeout=5)
        data = response.json()[0]

        quote = data["q"]
        author = data["a"]

    except:
        quote, author = random.choice(backup_quotes)

    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO quotes(quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()

    cursor.execute("SELECT quote, author FROM quotes ORDER BY id DESC LIMIT 10")
    history = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)