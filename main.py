#!/usr/bin/env python3
"""
CCS 2025 Paper Scraper & Classifier
====================================
Semi-automatic scraper for ACM CCS 2025 proceedings.

A Chromium browser window will open. Please manually complete the
Cloudflare Turnstile challenge. Once done, the script takes over
automatically.

Usage:
  python main.py                    # Full pipeline
  python main.py --scrape-only      # Only scrape (extract sessions + abstracts)
  python main.py --classify-only    # Only classify (from cache)
  python main.py --output-only      # Only generate markdown (from cache)
  python main.py --force            # Force re-scrape and re-classify
"""

import argparse
import sys

import config
from scraper import scrape_all, load_cache
from classifier import classify_all_papers
from output import generate_markdown


def main():
    parser = argparse.ArgumentParser(
        description="CCS 2025 Paper Scraper & Classifier",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Full pipeline (semi-automatic)
  python main.py --scrape-only      # Just scrape
  python main.py --classify-only    # Classify from cache
  python main.py --output-only      # Generate MD from cached results
  python main.py --force            # Re-do everything
        """,
    )
    parser.add_argument("--scrape-only", action="store_true")
    parser.add_argument("--classify-only", action="store_true")
    parser.add_argument("--output-only", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    # Determine mode
    do_scrape = not (args.classify_only or args.output_only)
    do_classify = not (args.scrape_only or args.output_only)
    do_output = not (args.scrape_only or args.classify_only)

    if args.scrape_only:
        do_scrape, do_classify, do_output = True, False, False
    elif args.classify_only:
        do_scrape, do_classify, do_output = False, True, False
    elif args.output_only:
        do_scrape, do_classify, do_output = False, False, True

    print("=" * 60)
    print("  CCS 2025 Paper Scraper & Classifier")
    print(f"  Mode: {'Scrape' if do_scrape else ''}"
          f"{' + Classify' if do_classify else ''}"
          f"{' + Output' if do_output else ''}")
    print("=" * 60)

    # ── Step 1: Scrape ──
    sessions = {}
    papers = []
    if do_scrape:
        print("\n[STEP 1/3] Scraping papers (semi-automatic)...")
        sessions, papers = scrape_all(force=args.force)
    else:
        cache = load_cache(config.PAPERS_JSON)
        papers = cache.get("papers", [])
        sessions = cache.get("sessions", {})
        if not papers:
            print("[ERROR] No cached papers found. Run with --scrape-only first.")
            sys.exit(1)
        print(f"\n[INFO] Loaded {len(papers)} papers from cache.")

    # Assign pids if missing
    for p in papers:
        if "pid" not in p or not p["pid"]:
            p["pid"] = p.get("url", "").split("/")[-1] or str(hash(p["title"]) & 0xffff)

    # ── Step 2: Classify sub-areas ──
    if do_classify:
        print(f"\n[STEP 2/3] Classifying {len(papers)} papers into sub-areas...")
        papers = classify_all_papers(papers, force=args.force)

    # ── Step 3: Generate Markdown ──
    if do_output:
        print(f"\n[STEP 3/3] Generating markdown...")
        generate_markdown(papers, sessions, config.OUTPUT_MD)

    print("\n" + "=" * 60)
    print("  Done!")
    print(f"  Output: {config.OUTPUT_MD}")
    print("=" * 60)


if __name__ == "__main__":
    main()
