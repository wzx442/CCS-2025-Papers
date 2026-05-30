# CCS 2025 Paper Scraper & Classifier

Semi-automatic scraper for ACM CCS 2025 proceedings (316 papers).

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
cp env.example .env  # then edit .env with your DeepSeek API key
```

## Usage

```bash
python main.py                  # Full pipeline (scrape + classify + output)
python main.py --scrape-only    # Only scrape
python main.py --classify-only  # Only classify (from cache)
python main.py --output-only    # Only generate MD (from cache)
```

## How it works

1. Opens a Chromium browser → user completes Cloudflare Turnstile manually
2. Extracts session structure and paper DOIs from the proceedings page
3. Visits each paper detail page to fetch title + abstract
4. Classifies papers into fine-grained sub-areas using DeepSeek API
5. Generates organized Markdown output

## Output

See [output/CCS2025.md](output/CCS2025.md) for the full categorized paper list (316 papers, 12 sessions).
