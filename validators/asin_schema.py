#!/usr/bin/env python3
"""15-Field Amazon Product Detail JSON Schema Completeness Validator."""

import argparse
import json
import sys
from typing import Any, Dict, Tuple

REQUIRED_FIELDS = [
    "asin",
    "title",
    "price",
    "currency",
    "buy_box_seller",
    "availability",
    "rating",
    "review_count",
    "bsr_rank",
    "category",
    "brand",
    "images",
    "bullet_points",
    "variants",
    "zip_code",
]

SAMPLE_PAYLOAD: Dict[str, Any] = {
    "asin": "B09V3KXJPB",
    "title": "Sample Wireless Noise Cancelling Headphones",
    "price": 199.99,
    "currency": "USD",
    "buy_box_seller": "Amazon.com",
    "availability": "In Stock",
    "rating": 4.6,
    "review_count": 4821,
    "bsr_rank": 14,
    "category": "Electronics > Headphones",
    "brand": "SampleBrand",
    "images": ["https://m.media-amazon.com/images/I/sample.jpg"],
    "bullet_points": ["Active noise cancellation", "30-hour battery life"],
    "variants": [{"color": "Black", "asin": "B09V3KXJPB"}],
    "zip_code": "10001",
}


def score_product_payload(payload: Dict[str, Any]) -> Tuple[float, list, list]:
    present, missing = [], []
    for field in REQUIRED_FIELDS:
        val = payload.get(field)
        if val is not None and val != "" and val != []:
            present.append(field)
        else:
            missing.append(field)
    pct = round((len(present) / len(REQUIRED_FIELDS)) * 100.0, 1)
    return pct, present, missing


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Amazon product JSON completeness (15 fields).")
    parser.add_argument("--file", help="Path to JSON file containing a product object.")
    parser.add_argument("--sample", action="store_true", help="Run against built-in sample payload.")
    args = parser.parse_args()

    if args.sample:
        data = SAMPLE_PAYLOAD
    elif args.file:
        with open(args.file, encoding="utf-8") as f:
            data = json.load(f)
    else:
        parser.print_help()
        return 1

    pct, present, missing = score_product_payload(data)
    print(f"Schema Completeness: {pct}% ({len(present)}/{len(REQUIRED_FIELDS)} fields)")
    print(f"Present: {', '.join(present)}")
    if missing:
        print(f"Missing: {', '.join(missing)}")
    return 0 if pct >= 80.0 else 2


if __name__ == "__main__":
    sys.exit(main())
