# Tools Setup

Two portable tools live here, used during `SETUP-GUIDE.md` Stage 0 and Stage 3. Both are
self-contained copies (not path references to anyone's machine) - install once per clone.

## 1. Site Scraper (`scrape-site.py`)

Pulls a content/structure baseline from a client's existing site before the brand intake
conversation - so you walk in already knowing their services, tone, and what copy is reusable.

**One-time setup:**
```bash
cd tools
pip install -r requirements.txt
playwright install chromium
```

**Usage:**
```bash
python scrape-site.py https://client-existing-site.com
python scrape-site.py https://client-existing-site.com/services --slug services
python scrape-site.py https://client-existing-site.com --playwright   # force JS rendering
```

Output lands in `tools/scraped-content/<slug>.md`. The script tries a fast static fetch
first and automatically retries with Playwright if the page looks JS-rendered (thin content).

## 2. Screenshot Tool (`screenshot.js`)

Takes a full-page screenshot of a URL or local file - used for visual verification during
builds and for the Stage 3 "it's alive" review with the client.

**One-time setup:**
```bash
cd tools
npm install
```

**Usage:**
```bash
node screenshot.js https://client-existing-site.com baseline.png
node screenshot.js ../_site/index.html homepage.png --width=1440
node screenshot.js ../_site/index.html mobile.png --width=390 --height=844
```

Flags: `--width=`, `--height=`, `--delay=<ms>` (wait before capture), `--no-animations`
(freeze CSS animations/transitions before capture - useful for consistent diffs).

## Notes

- Both tools are independent of each other - install only the one you need.
- `tools/scraped-content/` and `tools/node_modules/` are gitignored; they're working output, not part of the kit.
