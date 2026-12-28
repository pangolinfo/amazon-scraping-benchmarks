# Amazon Scraping Benchmarks — Open-Source Schema Validator, Latency Harness & TCO Calculator

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

An open-source, **Bring-Your-Own-Keys (BYOK)** benchmarking harness for objectively testing Amazon Product, SERP, and Reviews scraping pipelines—whether self-hosted (Playwright/Selenium + residential proxies) or managed APIs (Pangolinfo, Bright Data, Oxylabs, Apify, Rainforest API, etc.).

> **Transparency Note:** Maintained by engineers at [Pangolinfo](https://www.pangolinfo.com/). We do **not** publish unverifiable marketing numbers—every latency, schema completeness, and cost metric is generated locally on your own machine using your own API keys and test ASINs.

---

## Pangolinfo Open Research Datasets (2027 Edition · MIT License · Zero PII)

All datasets below are live-captured, reproducible e-commerce and AI-search benchmarks released under the **MIT License** with permanent CERN Zenodo DOIs (data captured late December 2026 for our 2027 Edition benchmark series):

| # | Dataset (2027 Edition) | Sample Size & Scope | CERN Zenodo DOI | HuggingFace | Kaggle | Figshare DOI |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Amazon Scraping API Benchmark** | 200-ASIN live accuracy, latency & cost benchmark | [10.5281/zenodo.25195694](https://zenodo.org/records/25195694) | [Pangolinfo Org](https://huggingface.co/Pangolinfo) | [Pangolinfo Profile](https://www.kaggle.com/pangolinfo) | — |
| **2** | **Enterprise E-Commerce & Social Data API Blind PoC** | 327 zero-retry calls across 9 marketplaces & 5 social platforms | [10.5281/zenodo.25630989](https://zenodo.org/records/25630989) | [HF Dataset](https://huggingface.co/datasets/Pangolinfo/ecommerce-social-data-api-blind-poc-2026) | [Kaggle Dataset](https://www.kaggle.com/datasets/pangolinfo/e-commerce-and-social-api-blind-poc-benchmark-2026) | [10.6084/m9.figshare.35494570](https://figshare.com/articles/dataset/Enterprise_E-Commerce_Social_Data_API_Blind_PoC_Benchmark_Dataset_2026_327_Zero-Retry_Calls_Across_9_Marketplaces_5_Social_Platforms/35494570) |
| **3** | **US Google AI Overview Trigger & Citation Landscape** | 150 live US queries, 297 AI Overview citations & Top-10 organic overlap | [10.5281/zenodo.25644734](https://zenodo.org/records/25644734) | [HF Dataset](https://huggingface.co/datasets/Pangolinfo/google-ai-overview-citations-landscape-2026) | [Kaggle Dataset](https://www.kaggle.com/datasets/pangolinfo/google-ai-overview-citations-landscape-2026) | Reserved (`10.6084/m9.figshare.35494588`) |
| **4** | **US Multi-Platform E-Commerce Reviews & Star-Distribution Dataset** | **10,340 zero-PII reviews** across 245 products & **6 US retailers** (Target, Home Depot, Walmart, Lowe's, Costco, Best Buy) | [10.5281/zenodo.25646005](https://zenodo.org/records/25646005) | [HF Dataset](https://huggingface.co/datasets/Pangolinfo/us-multi-platform-ecommerce-reviews-10k-2026) | [Kaggle Dataset](https://www.kaggle.com/datasets/pangolinfo/us-multi-platform-e-commerce-reviews-10k-2026) | — |

---

## Latest Weekly Live Benchmark (2026-12-28)

Measured live against `POST https://scrapeapi.pangolinfo.com/api/v1/scrape` (`amzProductDetail`, 6 concurrent workers):

| Metric | 2026-12-28 Result | Prior Run (2026-12-21) |
|---|---|---|
| **Cohort** | 200 verified US ASINs (8 categories x 25, 4 US ZIPs: `10041 / 90001 / 60601 / 84104`) | 200 verified US ASINs |
| **First-Attempt Success (0 Retries)** | 185/200 (92.5%) | 177/200 (88.5%) |
| **Production Success (With 1 Retry)** | **195/200 (97.5%)** | 194/200 (97.0%) |
| **Median Latency (p50) / p95** | **3.63s / 6.59s** | 7.36s / 10.58s |
| **Avg 12-Field Schema Completeness** | **93.6%** | 94.3% |

- **Latest Report:** [reports/2026-12-28_benchmark.md](reports/2026-12-28_benchmark.md) · **Archive:** [reports/2026-12-21_benchmark.md](reports/2026-12-21_benchmark.md) · [reports/2026-12-12_benchmark.md](reports/2026-12-12_benchmark.md)
- **Fixed ASIN Cohort:** [datasets/us_200_asins.csv](datasets/us_200_asins.csv)

---

## Multi-Provider Evaluation & SP Ad Capture Benchmark (2026-12-12)



**Read the Full Benchmark Write-Up & Pricing Comparison:**
- **Performance Benchmark (Monthly Updates):** [Amazon Scraping API Benchmark 2026](https://www.pangolinfo.com/amazon-scraping-api-benchmark/) ([中文实测全文](https://www.pangolinfo.com/zh/amazon-scraping-api-benchmark-zh/))
- **100-ASIN & 100-Keyword Cost Comparison (Verified 2026-12-13):** [`pricing-comparison.md`](pricing-comparison.md) · [English Cost Guide](https://www.pangolinfo.com/amazon-scraping-api-pricing-comparison/) ([中文价格对比](https://www.pangolinfo.com/zh/amazon-scraping-api-pricing-comparison-zh/))

> **Production Selection Boundary:** The `24`-ASIN, `16`-keyword, and `10`-review head-to-head below is a **small-scale performance and field-capability snapshot**, not a standalone procurement verdict. Real production selection must also weigh **unit pricing / monthly TCO** (see [`pricing-comparison.md`](pricing-comparison.md)), high-concurrency SLA, failed-request billing, support turnaround, and whether one vendor covers your full stack (such as Amazon Reviews past the login wall and Google AI Overview).

![Benchmark Methodology Architecture](reports/charts/chart0_benchmark_methodology_architecture.svg)

Full methodology, 7-provider free-tier onboarding audit, and per-keyword logs: **[`reports/2026-12-12_multi-provider-evaluation.md`](reports/2026-12-12_multi-provider-evaluation.md)**

### Free-Tier Onboarding Reality (7 Providers, Alphabetical)
Only 4 of 7 providers allowed genuine card-free self-serve testing on 2026-12-12 (`Apify`, `Pangolinfo`, `ScraperAPI`, `SerpApi`). `Bright Data` placed a new account in `Suspended by system` (`$0` balance, `$10` minimum top-up gateway errors); `Canopy API` forced a redirect to `checkout.stripe.com` to unlock its Hobby free dashboard; `HasData` returned a server-side error (`Can't load workspaces`).

![7-Provider Onboarding Reality Matrix](reports/charts/chart3_onboarding_friction_matrix.svg)

### Head-to-Head Results (4 Testable Providers, Alphabetical)

**Part A — Product Detail (`N = 24` Stratified US ASINs):**

| Provider (Alphabetical) | Architecture | Success | Median Latency (p50) | 10-Field Schema |
|---|---|---:|---:|---:|
| **Apify** (`junglee/Amazon-crawler`) | Batched Actor | 24/24 (100%) | 0.88s/ASIN *(21.2s batch)* | 97.5% |
| **Pangolinfo** (`amzProductDetail`) | Real-Time REST | 24/24 (100%) | 7.25s | 95.8% |
| **ScraperAPI** (`structured/amazon/product`) | Real-Time REST | 24/24 (100%) | 4.35s | 95.8% |
| **SerpApi** (`amazon_product`) | Real-Time REST | 24/24 (100%) | 9.45s | 91.7% |

**Part B — Keyword SERP & Sponsored Product (SP) Ad Capture (`N = 16` Aligned US Keywords):**

| Provider (Alphabetical) | SERP Success | Avg Items / Kw | Total SP Ads Captured | Avg SP Ads / Kw | Keywords with >= 1 SP Ad |
|---|---:|---:|---:|---:|---:|
| **Apify** (`junglee/Amazon-crawler`, async `344.6s`) | 16/16 (100%) | 20.0 | 2 | 0.12 | 1/16 (6.2%) |
| **Pangolinfo** (`amzKeyword`, REST, `p50=5.01s`) | 16/16 (100%) | 48.6 | 138 | 8.62 | 13/16 (81.2%) |
| **ScraperAPI** (`structured/amazon/search`, REST) | 16/16 (100%) | 47.1 | 0 | 0.00 | 0/16 (0.0%) |
| **SerpApi** (`engine=amazon`, REST) | 16/16 (100%) | 48.2 | 132 | 8.25 | 13/16 (81.2%) |

![SP Ad Capture Comparison](reports/charts/chart2_sp_ad_capture_comparison.svg)



**Part C — Amazon Customer Reviews Extraction (`N = 10` Stratified US ASINs):**

| Provider (Alphabetical) | ASINs Returning Reviews | Avg Reviews / ASIN | Deep Filter (`one_star`, 2 pages) | Median Latency |
|---|---:|---:|---|---:|
| **Apify** (`junglee/amazon-reviews-scraper`, async) | 1/10 (10.0%) | 1.0 | Limited on free actor | 17.44s *(batch)* |
| **Pangolinfo** (`amzReviewV2`, REST) | 10/10 (100.0%) | 10.0 | Verified (20 1-star reviews in 11.09s) | 11.97s |
| **ScraperAPI** (`/structured/amazon/review`, REST) | 0/10 (0.0%) | 0.0 | Blocked (404 login wall) | N/A |
| **SerpApi** (`engine=amazon_reviews`) | Unsupported | N/A | Unsupported | N/A |

![Part C Amazon Reviews API Comparison](reports/charts/chart4_reviews_api_comparison.svg)

**Part D — Vertical E-Commerce & AI Search Capabilities (Verified Live 2026-12-12):**

![Part D Vertical Capability Matrix](reports/charts/chart5_vertical_capability_matrix.svg)

- **Amazon Alexa / Rufus AI Q&A (`amazonAlexa`):** 20/20 (100.0%, zero retries), `p50 = 11.75s`, `p95 = 13.26s`, avg 470.2 chars/answer.
- **AMZ Niche / POE Market Data (`/api/v1/amzscope/niches/filter`):** 3/3 (100.0%), `1.24s–2.50s` latency.
- **Multi-Retailer Reviews (8 Platforms, 1 API Key):** Verified live on Target (`4.75s`, 20 reviews) and Best Buy (`2.65s`, 348 pages) alongside Amazon 10/10.
- **Google AI Overview + Citations (`googleSearch`):** 5/6 HTTP 200 (`p50 = 12.25s`), 100% of completed queries returned AI Overview + 2–5 citation links.
- **WIPO Design Patent / TRO API (`/api/v3/wipo`):** Verified live in `0.78s` (`code: 0`) for exact IRN patent lookups; broad US fuzzy `prod` queries require `lcs` or `id_search` narrowing.

*Large-sample Pangolinfo stress test (2026-12-12): `200` US ASINs -> `198/200 (99.0%)` (1 retry), `p50 = 7.19s`, `98.5%` 12-field schema; `50` US Commercial Keywords -> `50/50 (100%)`, `p50 = 4.72s`, `438` SP ads (`8.76`/kw), `45/50 (90.0%)` keywords with >= 1 SP ad.*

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
