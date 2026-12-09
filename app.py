
from flask import Flask, render_template, jsonify
import requests
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "quotes.db"
API_URL = "https://dummyjson.com/quotes/random"


# Allow GitHub Pages to communicate with Render
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


# Create database table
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


# Initialize database for Render
init_db()


# Get the latest 10 saved quotes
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


# Homepage for local Flask application
@app.route("/")
def home():
    return render_template("index.html")


# Generate and save a random quote
@app.route("/api/quote", methods=["POST"])
def fetch_quote():
    try:
        response = requests.get(API_URL, timeout=10)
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


# Display quote history
@app.route("/api/history", methods=["GET"])
def history():
    try:
        return jsonify({"history": get_history()})

    except sqlite3.Error:
        return jsonify({
            "history": [],
            "message": "Unable to load quote history."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
