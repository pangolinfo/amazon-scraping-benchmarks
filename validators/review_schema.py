#!/usr/bin/env python3
"""10-Field Amazon Reviews / VOC JSON Schema Completeness Validator."""

import argparse
import json
import sys
from typing import Any, Dict, List, Tuple

REVIEW_FIELDS = [
    "review_id",
    "asin",
    "rating",
    "title",
    "body",
    "date",
    "verified_purchase",
    "variant",
    "helpful_votes",
    "author_name",
]

SAMPLE_REVIEWS: List[Dict[str, Any]] = [
    {
        "review_id": "R3SAMPLE0001",
        "asin": "B09V3KXJPB",
        "rating": 5.0,
        "title": "Solid battery life and comfortable fit",
        "body": "Used daily on flights for three weeks. Noise cancellation handles cabin hum cleanly.",
        "date": "2026-11-18",
        "verified_purchase": True,
        "variant": "Color: Black",
        "helpful_votes": 12,
        "author_name": "Alex M.",
    }
]


def score_reviews(reviews: List[Dict[str, Any]]) -> Tuple[float, int]:
    if not reviews:
        return 0.0, 0
    scores = []
    for rev in reviews:
        hit = sum(1 for k in REVIEW_FIELDS if rev.get(k) is not None and rev.get(k) != "")
        scores.append((hit / len(REVIEW_FIELDS)) * 100.0)
    return round(sum(scores) / len(scores), 1), len(reviews)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Amazon review JSON array for VOC pipelines.")
    parser.add_argument("--file", help="Path to JSON file containing a list of review objects.")
    parser.add_argument("--sample", action="store_true", help="Run against built-in sample review list.")
    args = parser.parse_args()

    if args.sample:
        data = SAMPLE_REVIEWS
    elif args.file:
        with open(args.file, encoding="utf-8") as f:
            data = json.load(f)
    else:
        parser.print_help()
        return 1

    avg_pct, count = score_reviews(data)
    print(f"VOC Review Schema Completeness: {avg_pct}% across {count} review(s)")
    return 0 if avg_pct >= 80.0 else 2


if __name__ == "__main__":
    sys.exit(main())
