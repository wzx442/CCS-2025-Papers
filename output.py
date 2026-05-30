"""
CCS 2025 Markdown Output Generator
==================================
Generates organized markdown from classified papers.
"""

import os
from collections import Counter


def generate_markdown(papers: list[dict], sessions: dict, output_path: str) -> str:
    """
    Generate markdown from classified papers grouped by ACM session.
    """
    # Group papers by session (broad category)
    grouped: dict[str, list[dict]] = {}
    for p in papers:
        cat = p.get("session", "Other Sessions")
        grouped.setdefault(cat, []).append(p)

    # Sort sessions by paper count (descending)
    sorted_cats = sorted(grouped.keys(), key=lambda c: (-len(grouped[c]), c))

    lines = []
    lines.append("# CCS 2025 Accepted Papers")
    lines.append("")
    lines.append(f"> **Total papers: {len(papers)}** | ")
    lines.append(f"> Sessions: {len(sorted_cats)} | ")
    lines.append(f"> Generated from [ACM CCS 2025 Proceedings]"
                 f"(https://dl.acm.org/doi/proceedings/10.1145/3719027)")
    lines.append("")

    # Also show sub-area taxonomy reference
    sub_areas = Counter(p.get("sub_area", "N/A") for p in papers if p.get("sub_area"))
    lines.append(f"> Unique sub-areas: {len(sub_areas)}")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Table of Contents
    lines.append("## Table of Contents")
    lines.append("")
    for cat in sorted_cats:
        count = len(grouped[cat])
        anchor = cat.lower().replace(" ", "-").replace("/", "").replace("&", "").replace("'", "")
        lines.append(f"- [{cat} ({count})](#{anchor})")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Each session as a section
    for cat in sorted_cats:
        cat_papers = grouped[cat]
        lines.append(f"## {cat}")
        lines.append("")
        lines.append(f"*{len(cat_papers)} papers*")
        lines.append("")
        lines.append("| Paper | Sub-area |")
        lines.append("|-------|----------|")

        cat_papers.sort(key=lambda p: (p.get("sub_area", ""), p.get("title", "")))

        for p in cat_papers:
            title = p.get("title", "Unknown")
            url = p.get("url", "")
            sub_area = p.get("sub_area", "—")

            title_escaped = title.replace("|", "\\|")
            if url:
                title_md = f"[{title_escaped}]({url})"
            else:
                title_md = title_escaped

            lines.append(f"| {title_md} | {sub_area} |")

        lines.append("")
        lines.append("---")
        lines.append("")

    # Statistics section
    lines.append("## Statistics")
    lines.append("")
    lines.append("| Session / Track | Paper Count |")
    lines.append("|-----------------|-------------|")
    for cat in sorted_cats:
        lines.append(f"| {cat} | {len(grouped[cat])} |")
    lines.append(f"| **Total** | **{len(papers)}** |")
    lines.append("")

    # Sub-area details
    lines.append("## Sub-Area Distribution")
    lines.append("")
    sub_area_counts = Counter(
        p.get("sub_area", "N/A") for p in papers if p.get("sub_area")
    )
    lines.append("| Sub-area | Count |")
    lines.append("|----------|-------|")
    for area, count in sub_area_counts.most_common():
        lines.append(f"| {area} | {count} |")
    lines.append("")

    # Write
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    content = "\n".join(lines)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[INFO] Markdown written to: {output_path}")
    return output_path


if __name__ == "__main__":
    sample = [
        {
            "pid": "1",
            "session": "Machine Learning and Security",
            "title": "Privacy-Preserving Federated Learning with Secure Aggregation",
            "url": "https://dl.acm.org/doi/10.1145/0000001",
            "sub_area": "Federated Learning",
        },
        {
            "pid": "2",
            "session": "LLMs and Web Security",
            "title": "Oedipus: LLM-enhanced Reasoning CAPTCHA Solver",
            "url": "https://dl.acm.org/doi/10.1145/0000002",
            "sub_area": "LLM for Security",
        },
        {
            "pid": "3",
            "session": "Machine Learning and Security",
            "title": "CryptGNN: Enabling Secure Inference for Graph Neural Networks",
            "url": "https://dl.acm.org/doi/10.1145/0000003",
            "sub_area": "Secure Inference",
        },
    ]
    generate_markdown(sample, {}, "output/test_CCS2025.md")
    print("Test output generated.")
