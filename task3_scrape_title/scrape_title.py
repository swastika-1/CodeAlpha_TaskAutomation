"""
TASK 3: Scrape the title of a webpage and save it to a file.
Concepts Used: requests, re, file handling, os
"""

import os
import re
import json
import requests
from datetime import datetime


# Regex to extract <title>…</title> (handles multi-line and attributes)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)

# Regex to strip HTML entities & tags from the title text
HTML_TAG_RE   = re.compile(r"<[^>]+>")
HTML_ENTITY_RE = re.compile(r"&[a-zA-Z]+;|&#\d+;|&#x[0-9a-fA-F]+;")

ENTITY_MAP = {
    "&amp;": "&", "&lt;": "<", "&gt;": ">",
    "&quot;": '"', "&apos;": "'", "&nbsp;": " ",
}

# Default list of URLs to scrape (can also be overridden at call time)
DEFAULT_URLS = [
    "https://www.wikipedia.org",
    "https://www.python.org",
    "https://github.com",
    "https://news.ycombinator.com",
    "https://www.bbc.com/news",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}


def clean_title(raw: str) -> str:
    """Strip tags, decode common HTML entities, and normalise whitespace."""
    text = HTML_TAG_RE.sub("", raw)
    for entity, char in ENTITY_MAP.items():
        text = text.replace(entity, char)
    # Decode remaining numeric entities crudely
    text = HTML_ENTITY_RE.sub(" ", text)
    return " ".join(text.split()).strip()


def scrape_title(url: str, timeout: int = 10) -> dict:
    """
    Fetch a URL and extract its page <title>.

    Args:
        url:     Full URL to fetch.
        timeout: Request timeout in seconds.

    Returns:
        Dict with keys: 'url', 'title', 'status_code', 'success', 'error'.
    """
    record = {
        "url":         url,
        "title":       None,
        "status_code": None,
        "success":     False,
        "error":       None,
        "scraped_at":  datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    try:
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        record["status_code"] = response.status_code

        if response.status_code != 200:
            record["error"] = f"HTTP {response.status_code}"
            return record

        match = TITLE_RE.search(response.text)
        if match:
            record["title"]   = clean_title(match.group(1))
            record["success"] = True
        else:
            record["error"] = "No <title> tag found in page."

    except requests.exceptions.ConnectionError:
        record["error"] = "Connection error – check your internet connection."
    except requests.exceptions.Timeout:
        record["error"] = f"Request timed out after {timeout}s."
    except requests.exceptions.RequestException as exc:
        record["error"] = str(exc)

    return record


def scrape_multiple(urls: list, timeout: int = 10) -> list:
    """Scrape titles from a list of URLs and return a list of result dicts."""
    results = []
    for i, url in enumerate(urls, start=1):
        print(f"  [{i}/{len(urls)}] Fetching: {url}")
        r = scrape_title(url, timeout)
        if r["success"]:
            print(f"         ✓ Title: {r['title']}")
        else:
            print(f"         ✗ Error: {r['error']}")
        results.append(r)
    return results


def save_results(results: list, txt_path: str, json_path: str) -> None:
    """Save scraped titles to both a human-readable .txt and a .json file."""
    os.makedirs(os.path.dirname(txt_path), exist_ok=True)

    # ── Plain-text report ─────────────────────────────────────────────────────
    with open(txt_path, "w", encoding="utf-8") as fh:
        fh.write("=" * 60 + "\n")
        fh.write("  WEB PAGE TITLES – SCRAPE REPORT\n")
        fh.write(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        fh.write("=" * 60 + "\n\n")

        success = [r for r in results if r["success"]]
        failed  = [r for r in results if not r["success"]]

        fh.write(f"  Scraped: {len(results)}  |  "
                 f"Success: {len(success)}  |  Failed: {len(failed)}\n\n")

        fh.write("SUCCESSFUL\n" + "-" * 40 + "\n")
        for r in success:
            fh.write(f"URL   : {r['url']}\n")
            fh.write(f"Title : {r['title']}\n")
            fh.write(f"At    : {r['scraped_at']}\n\n")

        if failed:
            fh.write("FAILED\n" + "-" * 40 + "\n")
            for r in failed:
                fh.write(f"URL   : {r['url']}\n")
                fh.write(f"Error : {r['error']}\n\n")

    print(f"Text report saved → {txt_path}")

    # ── JSON export ───────────────────────────────────────────────────────────
    with open(json_path, "w", encoding="utf-8") as jf:
        json.dump(results, jf, indent=2, ensure_ascii=False)
    print(f"JSON export saved → {json_path}")


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    BASE = os.path.dirname(os.path.abspath(__file__))

    TXT_OUTPUT  = os.path.join(BASE, "..", "outputs", "scraped_titles.txt")
    JSON_OUTPUT = os.path.join(BASE, "..", "outputs", "scraped_titles.json")

    print("=" * 60)
    print("  TASK 3 – Scrape Web Page Titles")
    print("=" * 60)
    print(f"  URLs to scrape: {len(DEFAULT_URLS)}")
    print()

    results = scrape_multiple(DEFAULT_URLS)

    print()
    save_results(results, TXT_OUTPUT, JSON_OUTPUT)
