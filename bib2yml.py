#!/usr/bin/env python3
"""
bib2yml.py — Convert BibTeX (.bib) to Hugo publications.yml

Usage:
  python3 bib2yml.py references.bib
  python3 bib2yml.py references.bib -o data/publications.yml
  python3 bib2yml.py references.bib --selected-years 2024,2025,2026
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Install PyYAML:  pip install pyyaml", file=sys.stderr)
    sys.exit(1)


# ---------------------------------------------------------------------------
# Minimal BibTeX parser (no external bibtex parser required)
# ---------------------------------------------------------------------------

ENTRY_RE = re.compile(
    r"@(\w+)\s*\{\s*([^,]+)\s*,\s*(.*?)\n\s*\}",
    re.DOTALL | re.IGNORECASE,
)
FIELD_RE = re.compile(
    r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|[^,\n]+)",
    re.DOTALL,
)


def strip_braces(value: str) -> str:
    value = value.strip()
    if (value.startswith("{") and value.endswith("}")) or (
        value.startswith('"') and value.endswith('"')
    ):
        value = value[1:-1]
    # Collapse whitespace / latex-ish noise
    value = value.replace("\n", " ")
    value = re.sub(r"\s+", " ", value)
    value = value.replace(r"{\'e}", "é").replace(r"{\`e}", "è")
    value = value.replace(r"{\'a}", "á").replace(r"{\~a}", "ã")
    value = value.replace(r"{\c{c}}", "ç").replace(r"{\'c}", "ć")
    value = re.sub(r"[{}]", "", value)
    return value.strip()


def parse_bib(text: str) -> list[dict]:
    entries = []
    for m in ENTRY_RE.finditer(text):
        entry_type = m.group(1).lower()
        key = m.group(2).strip()
        body = m.group(3)
        fields = {"_type": entry_type, "_key": key}
        for fm in FIELD_RE.finditer(body):
            name = fm.group(1).lower()
            fields[name] = strip_braces(fm.group(2))
        entries.append(fields)
    return entries


# ---------------------------------------------------------------------------
# Map BibTeX → publications.yml schema
# ---------------------------------------------------------------------------

TYPE_MAP = {
    "article": "Journal",
    "inproceedings": "Conference",
    "conference": "Conference",
    "incollection": "Conference",
    "phdthesis": "Journal",
    "mastersthesis": "Journal",
    "thesis": "Journal",
    "techreport": "Workshop",
    "workshop": "Workshop",
    "misc": "Journal",
    "unpublished": "Journal",
    "software": "Tool",
}


def venue_of(e: dict) -> str:
    for k in ("journal", "booktitle", "school", "institution", "howpublished", "publisher"):
        if e.get(k):
            v = e[k]
            # Shorten common long booktitles a bit
            v = re.sub(r"^Proceedings of the\s+", "", v, flags=re.I)
            v = re.sub(r"^Proceedings of\s+", "", v, flags=re.I)
            return v
    return "Unknown"


def year_of(e: dict) -> int:
    y = e.get("year", "0")
    m = re.search(r"(\d{4})", str(y))
    return int(m.group(1)) if m else 0


def authors_of(e: dict) -> str:
    raw = e.get("author") or e.get("editor") or "Unknown"
    # BibTeX: "Last, First and Last2, First2"
    parts = re.split(r"\s+and\s+", raw, flags=re.I)
    names = []
    for p in parts:
        p = p.strip()
        if "," in p:
            last, first = [x.strip() for x in p.split(",", 1)]
            names.append(f"{first} {last}".strip())
        else:
            names.append(p)
    return ", ".join(names)


def guess_topics(title: str, venue: str) -> list[str]:
    text = f"{title} {venue}".lower()
    topics = []
    rules = [
        (["assurance", "safety", "security", "threat", "resilience", "jailbreak"], "Assurance"),
        (["robust", "adversarial", "attack", "perturb"], "ML safety"),
        (["monitor", "runtime", "testing", "test "], "Monitoring"),
        (["verif", "formal", "requirement"], "Verification"),
        (["tool", "dataset", "benchmark", "hugging", "pipeline"], "Tooling"),
        (["automotive", "autonomous", "avionics", "driving"], "Automotive"),
        (["medical", "health"], "Medical"),
    ]
    for keys, label in rules:
        if any(k in text for k in keys):
            topics.append(label)
    return topics or ["Tooling"]


def to_pub(e: dict, selected_years: set[int] | None) -> dict:
    title = e.get("title") or "Untitled"
    year = year_of(e)
    venue = venue_of(e)
    pub_type = TYPE_MAP.get(e.get("_type", ""), "Journal")
    selected = bool(selected_years and year in selected_years)

    return {
        "title": title,
        "authors": authors_of(e),
        "venue": venue,
        "year": year,
        "type": pub_type,
        "topics": guess_topics(title, venue),
        "abstract": e.get("abstract") or None,
        "bib": None,  # set to "filename.bib" if you store per-entry files
        "pdf": e.get("url") if (e.get("url") or "").endswith(".pdf") else None,
        "slides": None,
        "video": None,
        "code": None,
        "selected": selected,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Convert .bib to publications.yml")
    ap.add_argument("bib_file", type=Path, help="Input .bib file")
    ap.add_argument("-o", "--output", type=Path, default=None, help="Output YAML path")
    ap.add_argument(
        "--selected-years",
        default="",
        help="Comma-separated years to mark selected: true (e.g. 2024,2025,2026)",
    )
    args = ap.parse_args()

    text = args.bib_file.read_text(encoding="utf-8", errors="replace")
    entries = parse_bib(text)
    if not entries:
        print("No BibTeX entries found.", file=sys.stderr)
        sys.exit(1)

    selected_years = set()
    if args.selected_years.strip():
        selected_years = {int(x) for x in args.selected_years.split(",") if x.strip()}

    pubs = [to_pub(e, selected_years or None) for e in entries]
    # Newest first
    pubs.sort(key=lambda p: (-p["year"], p["title"]))

    out = args.output
    yaml_text = yaml.dump(
        pubs,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
        width=100,
    )

    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(yaml_text, encoding="utf-8")
        print(f"Wrote {len(pubs)} entries → {out}")
    else:
        print(yaml_text)


if __name__ == "__main__":
    main()
