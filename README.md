# ASCIIfi

A web app that converts any webpage into plain ASCII text, displayed in an Ubuntu terminal-style interface.

Paste a URL, click **[ ASCIIfi ]**, and get the page rendered as ASCII.

## Quick Start

```bash
pip install flask requests beautifulsoup4 html2text
python3 server.py
```

Open **http://localhost:5000** in your browser.

**Note:** For best results, install [w3m](https://w3m.sourceforge.net/) (`sudo apt install w3m`). The app falls back to `html2text` / BeautifulSoup if w3m is unavailable.

## Files

| File | Description |
|------|-------------|
| `server.py` | Flask backend — serves the app, fetches URLs, converts HTML to ASCII text (via w3m/html2text/BS4) |
| `app.html` | Frontend — single-page app with input and result views, terminal-style loading animation |
| `style.css` | Ubuntu terminal theme — title bar, scanlines, glow effects, responsive layout |

## How It Works

1. User enters a URL in the terminal prompt
2. Frontend POSTs to `/asciifi` with `{"url": "..."}`
3. Backend fetches the page and converts it to plain text (w3m preferred, with fallbacks)
4. Result is displayed in a scrollable terminal window with the page title in the title bar
