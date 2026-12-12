# Amazon Scraping Benchmarks — Open-Source Schema Validator, Latency Harness & TCO Calculator

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

An open-source, **Bring-Your-Own-Keys (BYOK)** benchmarking harness for objectively testing Amazon Product, SERP, and Reviews scraping pipelines—whether self-hosted (Playwright/Selenium + residential proxies) or managed APIs (Pangolinfo, Bright Data, Oxylabs, Apify, Rainforest API, etc.).

> **Transparency Note:** Maintained by engineers at [Pangolinfo](https://www.pangolinfo.com/). We do **not** publish unverifiable marketing numbers—every latency, schema completeness, and cost metric is generated locally on your own machine using your own API keys and test ASINs.

---

## Latest Weekly Live Benchmark (2026-12-12)

Measured live against `POST https://scrapeapi.pangolinfo.com/api/v1/scrape` (`amzProductDetail`, 6 concurrent workers):

| Metric | Measured Result |
|---|---|
| **Cohort** | 200 verified US ASINs (8 categories x 25, 4 US ZIPs: `10041 / 90001 / 60601 / 84104`) |
| **First-Attempt Success (0 Retries)** | 184/200 (92.0%) |
| **Production Success (With 1 Retry)** | **198/200 (99.0%)** |
| **Median Latency (p50) / p95** | **7.19s / 20.15s** |
| **Avg 12-Field Schema Completeness** | **98.5%** |

- **Full Report:** [reports/2026-12-12_benchmark.md](reports/2026-12-12_benchmark.md)
- **Fixed ASIN Cohort:** [datasets/us_200_asins.csv](datasets/us_200_asins.csv)

---

## Why This Repo Exists

Most "Best Amazon Scraper API" comparisons only list nominal per-request prices and skip the three metrics that actually determine production cost:

1. **Effective Schema Completeness (%)** — An HTTP `200 OK` response that misses `buy_box_seller`, `bsr_rank`, or `verified_purchase` is a silent pipeline failure.
2. **Tail Latency (p50 / p95 / p99)** — Critical for live AI agents, MCP servers, and real-time repricing.
3. **True Total Cost of Ownership (TCO)** — Comparing residential proxy bandwidth + headless browser compute + engineer maintenance hours against managed API credits at 100K, 1M, and 10M pages/month.

---

## What's Inside

| Module | Path | What It Does |
|---|---|---|
| **ASIN Schema Validator** | [`validators/asin_schema.py`](validators/asin_schema.py) | Scores any Amazon product JSON payload against 15 production fields (ASIN, title, price, currency, Buy Box, stock, rating, review count, BSR, category, variants, ZIP context). |
| **Reviews & VOC Validator** | [`validators/review_schema.py`](validators/review_schema.py) | Scores Amazon review JSON arrays against 10 VOC-critical fields (review ID, star rating, verified purchase flag, title, body, date, variant, helpful votes). |
| **Latency & Success Harness** | [`bench/run_benchmark.py`](bench/run_benchmark.py) | Runs concurrent BYOK requests against your configured endpoint(s), validates every response, and outputs a reproducible Markdown + CSV report (`p50/p95/p99`, HTTP 200 rate, field completeness). |
| **Build vs. Buy TCO Calculator** | [`bench/tco_calculator.py`](bench/tco_calculator.py) | CLI calculator estimating monthly TCO of in-house scraping (proxies + compute + parser maintenance hours) vs. managed API credits. |
| **Sample Datasets** | [`datasets/`](datasets/) | Starter public ASIN and keyword CSV sets for repeatable cross-provider testing. |

---

## Quick Start (Zero External Dependencies)

Works out of the box with **Python 3.9+ standard library** (no heavy installs required):

```bash
git clone https://github.com/pangolinfo/amazon-scraping-benchmarks.git
cd amazon-scraping-benchmarks

# 1. Validate a sample Amazon product JSON payload (15-field schema)
python3 validators/asin_schema.py --sample

# 2. Validate a sample Amazon review JSON payload (10-field VOC schema)
python3 validators/review_schema.py --sample

# 3. Estimate monthly Build vs. Buy TCO at 1M pages/month
python3 bench/tco_calculator.py --pages 1000000 --eng-hours 30 --eng-rate 85

# 4. Run a dry-run latency & schema benchmark (or pass --endpoint + --api-key for live BYOK runs)
python3 bench/run_benchmark.py --dry-run
```

---

## Scoring Methodology

### 1. Product Detail Schema (15 Fields)
Each JSON record is scored `0%–100%` across core commercial fields:
`asin`, `title`, `price`, `currency`, `buy_box_seller`, `availability`, `rating`, `review_count`, `bsr_rank`, `category`, `brand`, `images`, `bullet_points`, `variants`, `zip_code`.

### 2. Reviews / VOC Schema (10 Fields)
Each review object is scored across:
`review_id`, `asin`, `rating`, `title`, `body`, `date`, `verified_purchase`, `variant`, `helpful_votes`, `author_name`.

### 3. Effective Cost per 1,000 Valid Records
```text
Effective Cost / 1k Valid = (Total Spend) / (Valid Records with >= 80% Schema Score) * 1000
```
Failed requests, soft blocks, and partial parses inflate effective cost even when nominal unit pricing looks cheap.

---

## Related Engineering Guides & APIs

- **Build vs. Buy Cost Breakdown:** [In-House Web Scraping Cost Analysis (1M–10M Scale)](https://www.pangolinfo.com/in-house-web-scraping-cost-analysis/)
- **Reviews API Evaluation Guide:** [Amazon Reviews API Benchmark & Cost Guide](https://www.pangolinfo.com/amazon-reviews-api-benchmark/)
- **Structured Data APIs:** [Amazon Scraper API](https://www.pangolinfo.com/amazon-scraper-api/) · [Amazon Reviews API](https://www.pangolinfo.com/amazon-review-api/) · [Google AI Overview SERP API](https://www.pangolinfo.com/ai-overview-serp-api/) · [VOC Insight MCP](https://www.pangolinfo.com/voc-insight-mcp/)
- **Free Sandbox Testing:** Start with **60 Free Credits/month** (no credit card required) · Published **99% SLA** · Public-page-only extraction ([Documentation](https://docs.pangolinfo.com/en-index)).

---

## Contributing

PRs adding adapter templates for additional providers, marketplace-specific schema validators (DE/UK/JP/CA), or anonymized benchmark runs are welcome! See [LICENSE](LICENSE) (MIT).
