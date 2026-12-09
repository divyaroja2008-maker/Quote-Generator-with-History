
from flask import Flask, render_template, jsonify
import requests
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "quotes.db"
API_URL = "https://dummyjson.com/quotes/random"


# Create database and table
def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL,
            UNIQUE(text, author)
        )
    """)

    conn.commit()
    conn.close()


# IMPORTANT: Initialize database when app loads
# This works with both local Flask and Render Gunicorn
init_db()


# Get latest 10 quotes
def get_history():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT text, author, fetched_at
        FROM quotes
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return [dict(row) for row in rows]


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Fetch random quote
@app.route("/api/quote", methods=["POST"])
def fetch_quote():
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()

        data = response.json()

        quote = data.get("quote")
        author = data.get("author")

        if not isinstance(quote, str) or not quote.strip():
            raise ValueError("Invalid quote received")

        if not isinstance(author, str) or not author.strip():
            raise ValueError("Invalid quote author received")

        quote = quote.strip()
        author = author.strip()

        conn = sqlite3.connect(DATABASE)

        cursor = conn.execute("""
            INSERT OR IGNORE INTO quotes
            (text, author, fetched_at)
            VALUES (?, ?, ?)
        """, (
            quote,
            author,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        saved = cursor.rowcount == 1

        conn.commit()
        conn.close()

        return jsonify({
            "success": True,
            "quote": quote,
            "author": author,
            "saved": saved,
            "message": (
                "New quote saved!"
                if saved else "This quote is already in your history."
            ),
            "history": get_history()
        })

    except (requests.RequestException, ValueError):
        return jsonify({
            "success": False,
            "message": "Unable to fetch a quote right now. Please try again.",
            "history": get_history()
        }), 503

    except sqlite3.Error:
        return jsonify({
            "success": False,
            "message": "Unable to save the quote. Please try again.",
            "history": get_history()
        }), 500


# History API
@app.route("/api/history")
def history():
    return jsonify({
        "history": get_history()
    })


if __name__ == "__main__":
    app.run(debug=True)
