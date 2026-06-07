"""
Site Scraper - Stage 0 of SETUP-GUIDE.md
Usage: python scrape-site.py <URL> [--slug "my-slug"] [--out "./scraped-content"]

Fetches a web page, strips noise, converts to clean markdown, and saves to
<out>/<slug>.md - a content/structure baseline to read before the brand intake
conversation. Handles JS-rendered pages via a two-pass strategy:
  Pass 1 - standard HTTP request (fast, works for most pages)
  Pass 2 - Playwright (if installed), for heavy JS-rendered pages

Adapted from the wiki scraper at D:\\Projects\\ronit-agent\\scripts\\wiki\\scrape_web.py -
this copy is self-contained so the kit works on any machine it's cloned to.
"""

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
import html2text

DEFAULT_OUT = Path(__file__).resolve().parent / "scraped-content"

NOISE_PATTERNS = [
    r"^Loading\.\.\.$",
    r"^Cookie settings$",
    r"^We use cookies",
    r"^Search\.\.\.$",
    r"^⌘K$",
    r"^Was this page helpful\?$",
    r"^Log in$",
    r"^Console$",
]
NOISE_RE = re.compile("|".join(NOISE_PATTERNS), re.IGNORECASE)

STRIP_TAGS = ["script", "style", "nav", "footer", "header",
              "noscript", "svg", "button", "form", "iframe", "aside"]


def slug_from_url(url: str) -> str:
    parsed = urlparse(url)
    path = parsed.path.strip("/").replace("/", "-")
    path = re.sub(r"[^a-zA-Z0-9\-]", "", path)
    path = re.sub(r"-+", "-", path).strip("-")
    return path[:80] if path else parsed.netloc.replace(".", "-")


def fetch_static(url: str) -> str:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; PortfolioStarterKitBot/1.0)"}
    resp = requests.get(url, headers=headers, timeout=20)
    resp.raise_for_status()
    return resp.text


def fetch_playwright(url: str) -> str:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise RuntimeError("Playwright not installed. Run: pip install playwright && playwright install chromium")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="networkidle", timeout=30000)
        html = page.content()
        browser.close()
    return html


def html_to_markdown(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(STRIP_TAGS):
        tag.decompose()

    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = True
    h.ignore_emphasis = False
    h.body_width = 0          # no line-wrapping
    h.protect_links = False
    h.unicode_snob = True
    h.skip_internal_links = True

    md = h.handle(str(soup))
    return md


def clean_markdown(md: str) -> str:
    lines = md.splitlines()
    cleaned = []
    for line in lines:
        stripped = line.strip()
        if NOISE_RE.match(stripped):
            continue
        cleaned.append(line)

    # Collapse 3+ blank lines to 2
    result = re.sub(r"\n{3,}", "\n\n", "\n".join(cleaned))
    return result.strip()


def scrape(url: str, slug: str, out_dir: Path, force_playwright: bool = False) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{slug}.md"

    print(f"Fetching: {url}")

    if force_playwright:
        print("Mode: Playwright (forced)")
        html = fetch_playwright(url)
    else:
        print("Mode: static HTTP")
        html = fetch_static(url)

    md = html_to_markdown(html)
    cleaned = clean_markdown(md)

    # If content looks thin (likely JS-rendered shell), try Playwright
    word_count = len(cleaned.split())
    if word_count < 150 and not force_playwright:
        print(f"Thin content ({word_count} words) - retrying with Playwright...")
        try:
            html = fetch_playwright(url)
            md = html_to_markdown(html)
            cleaned = clean_markdown(md)
            word_count = len(cleaned.split())
            print(f"Playwright result: {word_count} words")
        except RuntimeError as e:
            print(f"Playwright unavailable: {e}")
            print("Proceeding with static result.")

    out_path.write_text(cleaned, encoding="utf-8")
    print(f"\nSaved: {out_path}")
    print(f"Words: {word_count}  |  Chars: {len(cleaned)}")
    return out_path


def main():
    parser = argparse.ArgumentParser(description="Scrape a web page to markdown for client intake research")
    parser.add_argument("url", help="URL to scrape")
    parser.add_argument("--slug", default=None, help="Output filename (without .md). Auto-derived from URL if omitted.")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="Output directory (default: ./scraped-content/)")
    parser.add_argument("--playwright", action="store_true", help="Force Playwright for JS-rendered pages")
    args = parser.parse_args()

    slug = args.slug or slug_from_url(args.url)
    out_dir = Path(args.out)

    out_path = scrape(args.url, slug, out_dir, force_playwright=args.playwright)
    print(f"\nDone. Read this file before the brand intake conversation:\n  {out_path}")


if __name__ == "__main__":
    main()
