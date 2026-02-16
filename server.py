#!/usr/bin/env python3
"""
ASCIIfi server - fetches web pages and converts them to ASCII text.
"""

import subprocess
import shutil
import os
from urllib.parse import urlparse

# Fix SSL certs for conda environments where the bundled CA certs may be incomplete
_sys_ca = "/etc/ssl/certs/ca-certificates.crt"
if os.path.exists(_sys_ca) and "REQUESTS_CA_BUNDLE" not in os.environ:
    os.environ["REQUESTS_CA_BUNDLE"] = _sys_ca
    os.environ.setdefault("SSL_CERT_FILE", _sys_ca)

from flask import Flask, request, jsonify, send_from_directory
import requests
from bs4 import BeautifulSoup

app = Flask(__name__, static_folder=None)

STATIC_DIR = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = 15
W3M_PATH = shutil.which("w3m")


def validate_url(url):
    """Validate and normalize URL. Returns normalized URL or None."""
    if not url or not isinstance(url, str):
        return None
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    parsed = urlparse(url)
    if not parsed.netloc:
        return None
    return url


def fetch_with_w3m(url):
    """Fetch and convert page using w3m -dump."""
    result = subprocess.run(
        [W3M_PATH, "-dump", "-cols", "100", url],
        capture_output=True, text=True, timeout=TIMEOUT
    )
    if result.returncode != 0:
        return None
    return result.stdout


def fetch_with_html2text(url):
    """Fetch page with requests, convert with html2text."""
    import html2text
    resp = requests.get(url, timeout=TIMEOUT, headers={
        "User-Agent": "Mozilla/5.0 (compatible; ASCIIfi/1.0)"
    })
    resp.raise_for_status()
    h = html2text.HTML2Text()
    h.body_width = 100
    h.ignore_images = True
    h.ignore_links = False
    return resp.text, h.handle(resp.text)


def fetch_with_bs4(url):
    """Fetch page with requests, extract text with BeautifulSoup."""
    resp = requests.get(url, timeout=TIMEOUT, headers={
        "User-Agent": "Mozilla/5.0 (compatible; ASCIIfi/1.0)"
    })
    resp.raise_for_status()
    return resp.text, BeautifulSoup(resp.text, "html.parser").get_text(
        separator="\n", strip=True
    )


def extract_title(html_content):
    """Extract <title> from HTML."""
    try:
        soup = BeautifulSoup(html_content, "html.parser")
        tag = soup.find("title")
        if tag and tag.string:
            return tag.string.strip()
    except Exception:
        pass
    return None


@app.route("/")
def index():
    return send_from_directory(STATIC_DIR, "app.html")


@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(STATIC_DIR, filename)


@app.route("/asciifi", methods=["POST"])
def asciifi():
    data = request.get_json(silent=True)
    if not data or "url" not in data:
        return jsonify({"error": "Missing 'url' in request body"}), 400

    url = validate_url(data["url"])
    if not url:
        return jsonify({"error": "Invalid URL"}), 400

    title = None
    text = None

    try:
        # Strategy 1: w3m (best output)
        if W3M_PATH:
            try:
                w3m_text = fetch_with_w3m(url)
                if w3m_text:
                    text = w3m_text
                    # Still fetch HTML to get the title
                    try:
                        resp = requests.get(url, timeout=TIMEOUT, headers={
                            "User-Agent": "Mozilla/5.0 (compatible; ASCIIfi/1.0)"
                        })
                        title = extract_title(resp.text)
                    except Exception:
                        pass
            except subprocess.TimeoutExpired:
                pass
            except Exception:
                pass

        # Strategy 2: html2text
        if text is None:
            try:
                html_content, text = fetch_with_html2text(url)
                title = extract_title(html_content)
            except Exception:
                pass

        # Strategy 3: BeautifulSoup get_text
        if text is None:
            html_content, text = fetch_with_bs4(url)
            title = extract_title(html_content)

    except requests.ConnectionError:
        return jsonify({"error": "Could not connect to the URL"}), 502
    except requests.Timeout:
        return jsonify({"error": "Request timed out"}), 504
    except requests.RequestException as e:
        return jsonify({"error": f"Failed to fetch URL: {str(e)}"}), 502
    except Exception as e:
        return jsonify({"error": f"Conversion failed: {str(e)}"}), 500

    if text is None:
        return jsonify({"error": "Could not convert page to text"}), 500

    return jsonify({
        "text": text,
        "title": title or url
    })


if __name__ == "__main__":
    print(f"w3m available: {W3M_PATH is not None} ({W3M_PATH})")
    app.run(host="0.0.0.0", port=5000, debug=True)
