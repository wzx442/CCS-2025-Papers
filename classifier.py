"""
CCS 2025 Paper Classifier
=========================
Uses DeepSeek API to assign fine-grained sub-areas to papers within each
broad session/category (as defined by ACM's own session structure).

The broad categories come from ACM DL; this module only classifies the
sub-area (second column in the final markdown table).
"""

import json
import os
import time
import requests
from collections import Counter
from tqdm import tqdm

import config

# ---------------------------------------------------------------------------
# Pre-defined sub-area taxonomy (focused on CCS topics)
# ---------------------------------------------------------------------------
DEFAULT_SUB_AREAS = {
    "Adversarial Machine Learning": ["Adversarial Examples", "Model Evasion", "Poisoning Attacks",
                                      "Backdoor Attacks", "Model Extraction"],
    "Privacy-Preserving ML": ["Federated Learning", "Differential Privacy", "Secure Inference",
                               "Split Learning", "Vertical FL", "Membership Inference"],
    "LLM Security": ["LLM Jailbreaking", "Prompt Injection", "LLM Safety/Alignment",
                     "LLM Privacy", "LLM Watermarking", "LLM for Security"],
    "Web Security": ["XSS/CSRF", "JavaScript Security", "Browser Security",
                     "Web Authentication", "Web Tracking", "WebAssembly"],
    "Network Security": ["TLS/HTTPS", "DNS Security", "DDoS Defense", "Traffic Analysis",
                         "Intrusion Detection", "Network Protocol Fuzzing"],
    "Software Security": ["Fuzzing", "Binary Analysis", "Vulnerability Detection",
                          "Symbolic Execution", "Program Analysis", "Exploitation"],
    "Systems Security": ["TEE/SGX", "Hardware Security", "OS Security", "Side Channels",
                         "Cloud Security", "Firmware Security", "Microarchitectural Attacks"],
    "Cryptography": ["Applied Cryptography", "Searchable Encryption", "Homomorphic Encryption",
                     "Zero-Knowledge Proofs", "Secure MPC", "Post-Quantum Cryptography",
                     "Threshold Cryptography", "Functional Encryption"],
    "Blockchain & Distributed Systems": ["Smart Contracts", "DeFi Security", "Consensus",
                                          "Layer 2", "MEV", "Blockchain Privacy"],
    "Authentication & Access Control": ["Password Security", "MFA", "Biometrics",
                                         "OAuth/SSO", "Access Control Policies"],
    "Privacy & Anonymity": ["Anonymous Communication", "Tor", "Differential Privacy",
                            "Data Privacy", "Censorship Circumvention", "Metadata Privacy"],
    "Formal Methods": ["Protocol Verification", "Security Proofs", "Model Checking",
                       "Information Flow", "Formal Verification"],
    "IoT & CPS": ["Automotive Security", "Drone Security", "Industrial Control",
                  "Smart Home", "Medical Devices"],
    "Usable Security": ["Security UX", "Privacy Decisions", "Developer Tools",
                        "Security Warnings", "Phishing", "Usable Crypto"],
    "Digital Forensics & Cybercrime": ["Malware Analysis", "Ransomware", "Botnet",
                                        "Fraud Detection", "Threat Intelligence"],
    "Mobile Security": ["Android Security", "iOS Security", "App Analysis",
                        "Mobile Privacy", "5G Security"],
    "AI for Security": ["ML-based Detection", "NLP for Security", "Graph Neural Networks",
                        "Reinforcement Learning for Security", "Anomaly Detection"],
}


CLASSIFICATION_SYSTEM_PROMPT = """You are an expert in computer security research classification, helping to categorize papers from ACM CCS (Computer and Communications Security).

You will be given a batch of papers, each with its ACM session category, title, and abstract.
Your task: assign a precise **sub_area** (2-5 words) to each paper.

## Rules:
- The sub_area should reflect the paper's SPECIFIC technical contribution.
- Prefer sub-areas from the taxonomy below when applicable.
- You may create new sub-areas if none fit.
- Be consistent and precise (e.g., use "Federated Learning" not "Machine Learning").
- The sub_area should help readers quickly identify relevant papers.

## Existing Sub-Area Taxonomy (reference; not exhaustive):
{taxonomy_text}

## Output Format (JSON only, no markdown):
```json
{{
  "classifications": [
    {{"pid": "paper_id", "sub_area": "Specific Sub-Area"}}
  ]
}}
```
"""


def build_taxonomy_text() -> str:
    """Format the sub-area taxonomy for the prompt."""
    lines = []
    for cat, subs in sorted(DEFAULT_SUB_AREAS.items()):
        lines.append(f"- **{cat}**: {', '.join(subs)}")
    return "\n".join(lines)


def classify_batch(papers_batch: list[dict]) -> list[dict]:
    """Send a batch to DeepSeek API for sub-area classification."""
    paper_texts = []
    for p in papers_batch:
        abstract = p.get("abstract", "")
        if len(abstract) > 800:
            abstract = abstract[:800] + "..."
        session = p.get("session", "Unknown")
        paper_texts.append(
            f"pid={p.get('pid', '')}\n"
            f"Session: {session}\n"
            f"Title: {p['title']}\n"
            f"Abstract: {abstract}\n"
        )

    papers_block = "\n---\n".join(paper_texts)
    taxonomy_text = build_taxonomy_text()
    system_prompt = CLASSIFICATION_SYSTEM_PROMPT.replace("{taxonomy_text}", taxonomy_text)

    user_prompt = (
        f"Classify each of the following {len(papers_batch)} papers into precise sub-areas:\n\n"
        f"{papers_block}\n\n"
        f"Return JSON with 'classifications' array containing 'pid' and 'sub_area' for each paper."
    )

    for attempt in range(config.RETRY_TIMES):
        try:
            resp = requests.post(
                f"{config.DEEPSEEK_BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {config.DEEPSEEK_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": config.DEEPSEEK_MODEL,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "temperature": 0.1,
                    "max_tokens": 4096,
                },
                timeout=120,
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"].strip()

            # Strip markdown fences
            if content.startswith("```"):
                lines = content.split("\n")
                content = "\n".join(lines[1:]) if len(lines) > 1 else content
                if content.endswith("```"):
                    content = content[:-3].strip()
                if content.startswith("json"):
                    content = content[4:].strip()

            parsed = json.loads(content)
            return parsed.get("classifications", [])

        except (json.JSONDecodeError, KeyError) as e:
            if attempt < config.RETRY_TIMES - 1:
                time.sleep(config.RETRY_DELAY * (attempt + 1))
            else:
                print(f"  [ERROR] Parse failure: {e}")
                return []
        except requests.RequestException as e:
            if attempt < config.RETRY_TIMES - 1:
                time.sleep(config.RETRY_DELAY * (attempt + 1))
            else:
                print(f"  [ERROR] API failure: {e}")
                return []
    return []


def classify_all_papers(papers: list[dict], force: bool = False) -> list[dict]:
    """Classify all papers into sub-areas using DeepSeek API."""
    # Load cache
    classified_map = {}
    if os.path.exists(config.CLASSIFIED_JSON):
        with open(config.CLASSIFIED_JSON, "r", encoding="utf-8") as f:
            classified_map = json.load(f).get("classifications", {})

    papers_needed = []
    for p in papers:
        pid = p.get("pid", "")
        if not force and pid in classified_map:
            p["sub_area"] = classified_map[pid].get("sub_area", "")
        else:
            papers_needed.append(p)

    if not papers_needed:
        print(f"[INFO] All {len(papers)} papers already classified. Use --force to redo.")
        return papers

    print(f"[INFO] Classifying {len(papers_needed)} papers "
          f"in batches of {config.CLASSIFY_BATCH_SIZE}...")

    batches = [
        papers_needed[i:i + config.CLASSIFY_BATCH_SIZE]
        for i in range(0, len(papers_needed), config.CLASSIFY_BATCH_SIZE)
    ]

    for batch in tqdm(batches, desc="Classifying sub-areas"):
        results = classify_batch(batch)

        for r in results:
            pid = r.get("pid", "")
            sub_area = r.get("sub_area", "General")
            classified_map[pid] = {"sub_area": sub_area}

            # Update papers list
            for p in papers:
                if p.get("pid") == pid:
                    p["sub_area"] = sub_area
                    break

        # Save after each batch
        with open(config.CLASSIFIED_JSON, "w", encoding="utf-8") as f:
            json.dump({"classifications": classified_map}, f, ensure_ascii=False, indent=2)

        time.sleep(config.BATCH_DELAY)

    # Fill missing
    for p in papers:
        if "sub_area" not in p:
            p["sub_area"] = ""

    # Report
    sub_counts = Counter(p.get("sub_area", "N/A") for p in papers if p.get("sub_area"))
    print("\n[INFO] Top sub-areas:")
    for area, count in sub_counts.most_common(15):
        print(f"  {area}: {count}")

    return papers


if __name__ == "__main__":
    from scraper import load_cache
    cache = load_cache("data/papers.json")
    papers = cache.get("papers", [])
    # Test with first batch
    test = papers[:5]
    for p in test:
        p["pid"] = p.get("pid", str(hash(p["title"]) & 0xffff))
    results = classify_batch(test)
    print(json.dumps(results, ensure_ascii=False, indent=2))
