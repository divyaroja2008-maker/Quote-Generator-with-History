
# Quote Generator with History

## 🌐 Live Demo

[Click here to open the live project](https://quote-generator-with-history-voj8.onrender.com)

## About

A web application that fetches random inspirational quotes from an external API and stores them in an SQLite database.

## Features

- Fetch random quotes using an external API.
- Display quote and author.
- Store quotes in SQLite database.
- Display the latest 10 saved quotes.
- Prevent duplicate quote entries.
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
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/divyaroja2008-maker/Quote-Generator-with-History.git
```

### 2. Open the Project Folder

```bash
cd Quote-Generator-with-History
```

### 3. Install Required Packages

```bash
py -m pip install -r requirements.txt
```

### 4. Run the Application

```bash
py app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

## Database

SQLite stores quote text, author names, and fetched timestamps. Duplicate quote-and-author combinations are ignored.

## API

DummyJSON Quotes API:

https://dummyjson.com/quotes/random

## Deployment

The application is deployed using Render and connected to GitHub for deployment updates.

## GitHub Repository

https://github.com/divyaroja2008-maker/Quote-Generator-with-History

## Author

Developed as a Virtual Works project.
