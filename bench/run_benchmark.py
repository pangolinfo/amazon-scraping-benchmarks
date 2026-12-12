#!/usr/bin/env python3
"""BYOK Latency & Schema Completeness Benchmark Harness (Stdlib-only)."""

import argparse
import csv
import json
import os
import statistics
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from validators.asin_schema import SAMPLE_PAYLOAD, score_product_payload


def percentile(values, pct):
    if not values:
        return 0.0
    s = sorted(values)
    k = max(0, min(len(s) - 1, int(round((pct / 100.0) * (len(s) - 1)))))
    return round(s[k], 3)


def run_single(endpoint: str, api_key: str, asin: str, timeout: int = 30):
    t0 = time.perf_counter()
    body = json.dumps({
        "url": f"https://www.amazon.com/dp/{asin}",
        "formats": ["json"],
        "parserName": "amzProductDetail",
    }).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            elapsed = time.perf_counter() - t0
            data = json.loads(raw)
            payload = data.get("data", data)
            if isinstance(payload, dict) and isinstance(payload.get("json"), list) and payload["json"]:
                payload = payload["json"][0]
            score, _, _ = score_product_payload(payload if isinstance(payload, dict) else {})
            return resp.status, elapsed, score
    except Exception as exc:
        return 0, time.perf_counter() - t0, 0.0


def main() -> None:
    p = argparse.ArgumentParser(description="Run BYOK Amazon scraping latency & schema benchmark.")
    p.add_argument("--asins", default="datasets/sample_asins.csv", help="CSV file with an 'asin' column.")
    p.add_argument("--endpoint", default="https://scrapeapi.pangolinfo.com/api/v2/scrape", help="Target REST endpoint.")
    p.add_argument("--api-key", default=os.environ.get("SCRAPE_API_KEY", ""), help="API key (or SCRAPE_API_KEY env).")
    p.add_argument("--dry-run", action="store_true", help="Validate harness locally without network calls.")
    args = p.parse_args()

    asins = []
    with open(args.asins, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            asins.append(row["asin"].strip())

    latencies, scores, ok_count = [], [], 0
    for asin in asins:
        if args.dry_run:
            sc, _, _ = score_product_payload(SAMPLE_PAYLOAD)
            latencies.append(0.01)
            scores.append(sc)
            ok_count += 1
        else:
            if not args.api_key:
                raise SystemExit("Error: pass --api-key or set SCRAPE_API_KEY (or use --dry-run).")
            code, sec, sc = run_single(args.endpoint, args.api_key, asin)
            latencies.append(sec)
            scores.append(sc)
            if code == 200:
                ok_count += 1

    print(f"=== Benchmark Summary ({len(asins)} ASINs | dry_run={args.dry_run}) ===")
    print(f"  HTTP 200 Rate         : {ok_count}/{len(asins)} ({ok_count/max(len(asins),1)*100:.1f}%)")
    print(f"  Latency p50 / p95     : {percentile(latencies, 50)}s / {percentile(latencies, 95)}s")
    print(f"  Avg Schema Score      : {statistics.mean(scores):.1f}%")


if __name__ == "__main__":
    main()
