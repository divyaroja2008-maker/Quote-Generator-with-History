## 🌐 Live Demo

# [Quote-Generator-with-History](https://quote-generator-with-history-voj8.onrender.com)
# Quote Generator with History

## About
A web application that fetches random inspirational quotes from an external API and stores them in an SQLite database.

## Features
- Fetch random quotes using an external API.
- Display quote and author.
- Store quotes in SQLite database.
- Display the latest 10 saved quotes.
- Prevent duplicate quote entries.
- Preserve quote history after restarting the application.
- Handle API errors gracefully.
- Responsive user interface.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- DummyJSON Quotes API

## Project Structure
```text
Quote-Generator-with-History/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

1. Clone the repository.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Database
SQLite stores quote text, author names, and fetched timestamps. Duplicate quote-and-author combinations are ignored.

## API
DummyJSON Quotes API: https://dummyjson.com/quotes/random

## Author
Developed as a Virtual Works project.
