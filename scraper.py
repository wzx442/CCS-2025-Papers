"""
CCS 2025 Paper Scraper (Semi-Automatic)
========================================
Uses Playwright in headed mode. The user manually passes Cloudflare
Turnstile, then the script automatically extracts session structure
(via hidden DOI inputs in the TOC) and paper metadata from detail pages.

Key insight: ACM DL proceedings page stores paper DOIs as a
comma-separated list in <input class="section--dois"> elements
within each .toc__section accordion tab. Paper titles and
abstracts are fetched from individual detail pages.
"""

import json
import os
import re
import sys
import time
from collections import OrderedDict

from bs4 import BeautifulSoup
from tqdm import tqdm

import config

IMPORT_MSG = """
╔══════════════════════════════════════════════════════════════╗
║  A Chromium browser window will open.                        ║
║  Please complete the Cloudflare verification MANUALLY        ║
║  in that window. Once the proceedings page loads with        ║
║  session lists and paper titles, the script continues        ║
║  automatically.                                              ║
╚══════════════════════════════════════════════════════════════╝
"""

# Sessions to skip (not regular research papers)
SKIP_SESSIONS = [
    "Keynote Talks", "Poster & Demo Session", "Doctoral Symposium",
    "Young Scholars Development Program", "Workshop Summaries",
]


# ---------------------------------------------------------------------------
# Phase 1: Extract DOI list from proceedings TOC
# ---------------------------------------------------------------------------

def wait_for_page_ready(page, timeout: int = None) -> bool:
    """Poll until TOC sections with DOIs appear (Cloudflare passed)."""
    timeout = timeout or config.WAIT_USER_TIMEOUT
    elapsed = 0
    while elapsed < timeout:
        try:
            has_content = page.evaluate("""() => {
                const dois = document.querySelectorAll('.section--dois');
                return dois.length > 0;
            }""")
            if has_content:
                return True
        except Exception:
            pass
        elapsed += config.POLL_INTERVAL
        time.sleep(config.POLL_INTERVAL)
    return False


def extract_sessions_and_dois(page) -> OrderedDict:
    """
    Extract session names and paper DOIs from the proceedings page.

    Returns OrderedDict: {canonical_session_name: [doi1, doi2, ...]}
    """
    html = page.content()
    soup = BeautifulSoup(html, "lxml")

    # Parse raw heading → DOI mapping from TOC
    raw_entries = []  # [(heading_text, [dois])]

    for section in soup.select(".toc__section"):
        heading = section.find("a", id=re.compile(r"^heading"))
        if not heading:
            continue
        heading_text = heading.get_text(strip=True)

        doi_input = section.find("input", class_="section--dois")
        if not doi_input:
            continue

        doi_value = doi_input.get("value", "")
        dois = [d.strip() for d in doi_value.split(",") if d.strip()]

        if dois:
            raw_entries.append((heading_text, dois))

    print(f"[INFO] Found {len(raw_entries)} TOC sections with DOIs.")
    total_dois = sum(len(d[1]) for d in raw_entries)
    print(f"[INFO] Total DOIs: {total_dois}")

    # ── Merge sessions with #N suffixes ──
    sessions = _merge_sessions(raw_entries)

    return sessions


def _merge_sessions(raw_entries: list[tuple]) -> OrderedDict:
    """
    Merge session headings that share the same canonical name
    (differ only by '#N' suffix).

    Example:
      "Session A7: Machine Learning and Security #1"
      "Session A7: Machine Learning and Security #2"
    → merged under "Machine Learning and Security"
    """
    groups = OrderedDict()

    for heading_text, dois in raw_entries:
        # Clean heading: strip "SESSION:" prefix and #N suffix
        cleaned = heading_text
        cleaned = re.sub(r'^SESSION:\s*', '', cleaned)          # Remove "SESSION: "
        cleaned = re.sub(r'\s*#\d+\s*$', '', cleaned).strip()    # Remove " #N"
        cleaned = re.sub(r'^Session\s+\w+\d*:\s*', '', cleaned)  # Remove "Session XN: "

        if cleaned not in groups:
            groups[cleaned] = []
        groups[cleaned].extend(dois)

    # Filter out non-paper sessions
    filtered = OrderedDict()
    for name, dois in groups.items():
        if not any(skip.lower() in name.lower() for skip in SKIP_SESSIONS):
            filtered[name] = dois

    print(f"[INFO] Merged into {len(filtered)} research sessions "
          f"({sum(len(d) for d in filtered.values())} papers).")
    return filtered


# ---------------------------------------------------------------------------
# Phase 2: Fetch paper titles & abstracts from detail pages
# ---------------------------------------------------------------------------

def fetch_paper_details_via_playwright(page, doi: str) -> dict:
    """
    Navigate to a paper detail page and extract title, authors, abstract.
    Returns {"title": ..., "authors": ..., "abstract": ...}
    """
    url = f"https://dl.acm.org/doi/{doi}"
    try:
        page.goto(url, timeout=30000, wait_until="domcontentloaded")
        time.sleep(1.5)

        details = page.evaluate("""() => {
            const result = {title: '', authors: '', abstract: ''};

            // Title: usually in <h1> or <title>
            const h1 = document.querySelector('h1');
            if (h1) result.title = h1.textContent.trim();

            // Authors
            const authorElems = document.querySelectorAll('.author-name, [class*="author"], .loa__item');
            if (authorElems.length > 0) {
                result.authors = [...authorElems].map(e => e.textContent.trim()).join(', ');
            }

            // Abstract
            const absSelectors = [
                '.abstractSection', '.abstract', '[id*="abstract"]',
                '[class*="Abstract"]', '.article__abstract', '.abstractInFull',
            ];
            for (const sel of absSelectors) {
                const el = document.querySelector(sel);
                if (el && el.textContent.trim().length > 50) {
                    result.abstract = el.textContent.trim();
                    break;
                }
            }
            if (!result.abstract) {
                // Fallback: find "Abstract" heading and next sibling
                const headings = document.querySelectorAll('h2, h3, h4, strong, b');
                for (const h of headings) {
                    if (/^abstract$/i.test(h.textContent.trim())) {
                        let next = h.nextElementSibling;
                        while (next && next.textContent.trim().length < 20) {
                            next = next.nextElementSibling;
                        }
                        if (next) result.abstract = next.textContent.trim();
                        break;
                    }
                }
            }
            return result;
        }""")
        return details
    except Exception as e:
        print(f"  [WARN] Failed {doi}: {e}")
        return {"title": "", "authors": "", "abstract": ""}


# ---------------------------------------------------------------------------
# Cache helpers
# ---------------------------------------------------------------------------

def load_cache(path: str) -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(path: str, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# Main routine
# ---------------------------------------------------------------------------

def scrape_all(force: bool = False):
    """Run the full semi-automatic scraping pipeline."""
    from playwright.sync_api import sync_playwright

    # ── Check cache ──
    cache = load_cache(config.PAPERS_JSON)
    if not force and cache.get("papers") and len(cache["papers"]) >= 200:
        print(f"[INFO] Loaded {len(cache['papers'])} papers from cache. Use --force to re-scrape.")
        return cache.get("sessions", {}), cache["papers"]

    # ── Phase 1: Extract DOIs from proceedings page ──
    print(IMPORT_MSG)

    with sync_playwright() as p:
        user_data_dir = os.path.abspath(config.BROWSER_DATA_DIR)
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )

        page = context.new_page()
        page.goto(config.PROCEEDINGS_URL, timeout=60000, wait_until="domcontentloaded")

        print("[INFO] Waiting for Cloudflare verification...")
        if not wait_for_page_ready(page):
            print("\n[ERROR] Timed out. Please complete the challenge and retry.")
            context.close()
            sys.exit(1)

        print("[INFO] Page ready! Extracting session structure and DOIs...\n")
        sessions = extract_sessions_and_dois(page)

        # ── Phase 2: Build paper list from DOIs ──
        papers = []
        for session_name, dois in sessions.items():
            for doi in dois:
                papers.append({
                    "pid": doi.split("/")[-1],
                    "doi": doi,
                    "url": f"https://dl.acm.org/doi/{doi}",
                    "session": session_name,
                    "title": "",
                    "authors": "",
                    "abstract": "",
                })

        total = len(papers)
        print(f"[INFO] {total} papers to fetch details for.")
        print("[INFO] Using browser session to avoid re-verification.\n")

        # ── Phase 3: Fetch detail pages ──
        papers_needing = [
            p for p in papers
            if force or not p.get("title") or not p.get("abstract")
        ]

        for i, paper in enumerate(tqdm(papers_needing, desc="Fetching details")):
            details = fetch_paper_details_via_playwright(page, paper["doi"])
            paper["title"] = details.get("title", paper["title"])
            paper["authors"] = details.get("authors", paper.get("authors", ""))
            paper["abstract"] = details.get("abstract", paper.get("abstract", ""))

            # Periodic save
            if (i + 1) % 25 == 0:
                save_cache(config.PAPERS_JSON, {"sessions": sessions, "papers": papers})

        context.close()

    # ── Final save ──
    save_cache(config.PAPERS_JSON, {"sessions": sessions, "papers": papers})

    with_title = sum(1 for p in papers if p.get("title"))
    with_abstract = sum(1 for p in papers if len(p.get("abstract", "")) > 50)
    print(f"\n[INFO] Done: {with_title}/{total} have titles, "
          f"{with_abstract}/{total} have abstracts.")
    return sessions, papers


if __name__ == "__main__":
    sessions, papers = scrape_all()
    print(f"\nSessions: {len(sessions)}")
    for name, dois in sessions.items():
        print(f"  [{len(dois)} papers] {name}")
    if papers:
        print(f"\nSample: {json.dumps(papers[0], ensure_ascii=False, indent=2)}")
