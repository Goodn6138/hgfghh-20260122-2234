# Simple Flask Repository

This repository contains a minimal Flask application demonstrating how to serve a static frontend and expose a backend route that uses the provided Python snippet.

## Files

- **index.html** – A basic HTML page displayed at the root URL (`/`).
- **app.py** – The Flask backend. It prints the string `hgfghh` to the console when the server starts (the original snippet) and provides two routes:
  - `/` – Serves `index.html`.
  - `/message` – Returns the string `hgfghh` as a plain‑text response.
- **requirements.txt** – Lists required Python packages (Flask).
- **README.md** – This documentation.

## Extra Description

The extra description supplied was the string `hgfghh`. It is used both in the printed console output and as the response from the `/message` endpoint.

## How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt
```
2. Start the Flask server:
```bash
python app.py
```
3. Open your browser and navigate to:
   - `http://127.0.0.1:5000/` to see the static HTML page.
   - `http://127.0.0.1:5000/message` to see the snippet output (`hgfghh`).
