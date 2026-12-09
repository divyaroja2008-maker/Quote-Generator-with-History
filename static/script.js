
const quoteText = document.getElementById("quote-text");
const quoteAuthor = document.getElementById("quote-author");
const historyList = document.getElementById("history-list");
const message = document.getElementById("message");
const generateBtn = document.getElementById("generate-btn");


async function generateQuote() {
    generateBtn.disabled = true;
    generateBtn.textContent = "Loading...";
    message.textContent = "";

    try {
        const response = await fetch("/api/quote", {
            method: "POST"
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.message || "Unable to fetch quote.");
        }

        quoteText.textContent = data.quote;
        quoteAuthor.textContent = "— " + data.author;
        message.textContent = data.message;

        displayHistory(data.history);

    } catch (error) {
        message.textContent = error.message;
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate New Quote";
    }
}


function displayHistory(quotes) {
    historyList.innerHTML = "";

    if (!quotes || quotes.length === 0) {
        historyList.textContent = "No quotes saved yet.";
        return;
    }

    quotes.forEach((quote) => {
        const item = document.createElement("div");
        item.className = "history-item";

        const text = document.createElement("p");
        text.textContent = "“" + quote.text + "”";

        const author = document.createElement("h4");
        author.textContent = "— " + quote.author;

        const date = document.createElement("small");
        date.textContent = "Saved: " + quote.fetched_at;

        item.appendChild(text);
        item.appendChild(author);
        item.appendChild(date);

        historyList.appendChild(item);
    });
}


async function loadHistory() {
    try {
        const response = await fetch("/api/history");

        if (!response.ok) {
            throw new Error("Could not load quote history.");
        }

        const data = await response.json();
        displayHistory(data.history);

    } catch (error) {
        historyList.textContent = error.message;
    }
}


// Load history when the webpage opens
loadHistory();
