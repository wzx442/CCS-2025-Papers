"""
CCS 2025 Paper Scraper - Configuration
"""

import os


def _load_dotenv(path: str = ".env"):
    """Minimal .env loader — no extra dependencies needed."""
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            key, val = key.strip(), val.strip()
            if key not in os.environ:
                os.environ[key] = val


_load_dotenv()

# --- DeepSeek API ---
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "sk")
DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_MODEL = "deepseek-v4-flash"

# --- Target ---
PROCEEDINGS_URL = "https://dl.acm.org/doi/proceedings/10.1145/3719027"

# --- Scraping ---
REQUEST_TIMEOUT = 30      # seconds
MAX_CONCURRENT = 6        # concurrent detail page fetches
RETRY_TIMES = 3
RETRY_DELAY = 2           # seconds

# --- Playwright ---
HEADLESS = False                      # MUST be False for manual Turnstile pass
WAIT_USER_TIMEOUT = 300               # max seconds to wait for user to complete Turnstile
POLL_INTERVAL = 2                     # seconds between DOM polls
BROWSER_DATA_DIR = "browser_data"     # persistent browser profile (keeps cookies)

# --- Caching ---
DATA_DIR = "data"
PAPERS_JSON = "data/papers.json"
CLASSIFIED_JSON = "data/classified.json"

# --- Output ---
OUTPUT_DIR = "output"
OUTPUT_MD = "output/CCS2025.md"

# --- Classification ---
CLASSIFY_BATCH_SIZE = 15
BATCH_DELAY = 1.0

# --- Session merge map ---
# ACM sometimes splits the same track across multiple #heading anchors.
# Keys are the canonical session name; values are regex patterns or substrings
# that match the split headings.
SESSION_MERGE_MAP = {
    # Example patterns — will be refined after seeing actual page structure
    # "Machine Learning and Security": ["Machine Learning", "ML"],
    # "Software Security": ["Software Security", "Software"],
}
