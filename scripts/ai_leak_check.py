#!/usr/bin/env python3
"""Pre-publish scanner for WP:AISIGNS AI writing tells, workflow leaks, and basic SEO checks."""

import argparse
import re
import sys
from pathlib import Path

AI_BUZZWORDS = [
    r"\bdelv(?:e|es|ed|ing)\b",
    r"\bunderscor(?:e|es|ed|ing)\b",
    r"\bshowcas(?:e|es|ed|ing)\b",
    r"\btapestry\b",
    r"\btestament to\b",
    r"\bpivotal\b",
    r"\bintricate\b",
    r"\bbeacon\b",
    r"\brealm\b",
    r"\bmultifaceted\b",
    r"\btransformative\b",
    r"\bgroundbreaking\b",
    r"\bbreathtaking\b",
    r"\bnestled in the heart of\b",
    r"\bseamless(?:ly)?\b",
    r"\bholistic\b",
    r"\bsynergy\b",
    r"\bparadigm\b",
    r"\bfostering\b",
]

AI_PATTERNS = [
    ("Negative parallelism", r"\b(?:it['’]?s|this is) not (?:just|merely|only) [^.!?\n]{3,80}[,;—–-] (?:it['’]?s|it is|this is)\b"),
    ("Dangling -ing tail", r",\s+(?:highlighting|underscoring|reflecting|marking|demonstrating|showcasing|emphasizing)\s+(?:its|the|a|broader)\b"),
    ("Phantom attribution", r"\b(?:some critics argue|observers have noted|industry reports suggest|experts widely agree|many users find)\b"),
    ("Formulaic transition", r"(?:^|\n|<p>)\s*(?:Moreover|Furthermore|In addition|Consequently|In conclusion|Ultimately),"),
    ("Chatbot wrapper", r"\b(?:I hope this helps|Here is the|Sure, here|As an AI|Keywords:)\b"),
]

WORKFLOW_LEAKS = [
    ("Workflow/bot leak", r"\b(?:AdSense|RPM|CPC|pytrends|Google Trends|topic queue|batch \d+|Day \d+|Antigravity|wp-json|Rank Math|ApexRank)\b"),
    ("Social/carousel leak", r"\b(?:swipe left|swipe right|link in bio|DM me|Instagram carousel|this carousel|this slide)\b"),
]


def strip_html(text: str) -> str:
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def scan_file(
    path: Path,
    keyword: str | None,
    forbid_words: list[str],
    min_words: int | None,
    max_words: int | None,
) -> int:
    raw = path.read_text(encoding="utf-8", errors="replace")
    plain = strip_html(raw)
    words = plain.split()
    word_count = len(words)

    print(f"File: {path}")
    print(f"Word count: {word_count}")

    issues = 0

    if min_words is not None and word_count < min_words:
        issues += 1
        print(f"[FAIL] Word count {word_count} is below minimum {min_words}.")
    if max_words is not None and word_count > max_words:
        print(f"[WARN] Word count {word_count} exceeds target maximum {max_words}.")

    if keyword:
        kw_hits = len(re.findall(re.escape(keyword), plain, flags=re.IGNORECASE))
        density = (kw_hits * len(keyword.split()) / max(word_count, 1)) * 100
        print(f"Focus keyword '{keyword}': {kw_hits} hits ({density:.2f}% density)")
        if density < 0.35 or density > 1.8:
            print(f"[WARN] Keyword density {density:.2f}% is outside recommended 0.5%–1.5% range.")
        first_ten_pct = " ".join(words[: max(1, word_count // 10)])
        if not re.search(re.escape(keyword), first_ten_pct, flags=re.IGNORECASE):
            print("[WARN] Focus keyword not found in first 10% of content.")

    buzz_hits = []
    for pat in AI_BUZZWORDS:
        matches = re.findall(pat, plain, flags=re.IGNORECASE)
        if matches:
            buzz_hits.extend(matches)
    if buzz_hits:
        print(f"\n[WARN] AI buzzwords ({len(buzz_hits)}): {', '.join(sorted(set(m.lower() for m in buzz_hits)))}")
        if len(buzz_hits) >= 3:
            issues += 1

    for label, pat in AI_PATTERNS:
        matches = re.findall(pat, raw, flags=re.IGNORECASE)
        if matches:
            issues += len(matches)
            print(f"[FAIL] {label} ({len(matches)}): {matches[:3]}")

    for label, pat in WORKFLOW_LEAKS:
        matches = re.findall(pat, plain, flags=re.IGNORECASE)
        if matches:
            issues += len(matches)
            print(f"[FAIL] {label} ({len(matches)}): {matches[:3]}")

    for word in forbid_words:
        if word and re.search(rf"\b{re.escape(word)}\b", plain, flags=re.IGNORECASE):
            issues += 1
            print(f"[FAIL] Forbidden word '{word}' found in text.")

    em_dashes = raw.count("—")
    if em_dashes > max(4, word_count // 300):
        print(f"[WARN] High em-dash count: {em_dashes} (consider varying punctuation)")

    if issues == 0:
        print("\nPASS: No critical AI tells or workflow leaks detected.")
        return 0
    print(f"\nFAIL: {issues} issue(s) found. Rewrite flagged lines before publishing.")
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan draft for WP:AISIGNS AI tells and workflow leaks.")
    parser.add_argument("file", type=Path, help="Path to HTML or Markdown draft")
    parser.add_argument("--keyword", type=str, default=None, help="Focus keyword to check density and placement")
    parser.add_argument("--forbid-words", type=str, default="", help="Comma-separated custom words/names to forbid in output")
    parser.add_argument("--min-words", type=int, default=None, help="Minimum target word count")
    parser.add_argument("--max-words", type=int, default=None, help="Maximum target word count")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 2
    forbid_list = [w.strip() for w in args.forbid_words.split(",") if w.strip()]
    return scan_file(args.file, args.keyword, forbid_list, args.min_words, args.max_words)


if __name__ == "__main__":
    sys.exit(main())
