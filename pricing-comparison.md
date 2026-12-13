# Amazon Scraping API Pricing Comparison (2026): 100-ASIN & 100-Keyword Monthly Cost Test

> **Verified Pricing Date:** 2026-12-13 (all self-serve tiers read from official public pricing pages)  
> **Companion Performance Benchmark:** [README.md](README.md) · [reports/2026-12-12_multi-provider-evaluation.md](reports/2026-12-12_multi-provider-evaluation.md)  
> **Full Bilingual Blog Guides:** [English Pricing Comparison](https://www.pangolinfo.com/amazon-scraping-api-pricing-comparison/) · [中文价格对比测算](https://www.pangolinfo.com/zh/amazon-scraping-api-pricing-comparison-zh/) · [Live Performance Benchmark](https://www.pangolinfo.com/amazon-scraping-api-benchmark/)

## Scope & Methodology

Our [2026-12-12 multi-provider performance benchmark](reports/2026-12-12_multi-provider-evaluation.md) (`N = 24` ASINs, `16` keywords, `10` review pages) measures small-scale latency and field capability. Real production procurement also depends on **unit cost, domain credit multipliers, failed-request billing, concurrency limits, support turnaround, and multi-endpoint coverage**.

This document compares actual monthly self-serve bills across the four providers that passed card-free signup (`Apify`, `Pangolinfo`, `ScraperAPI`, `SerpApi`, strictly alphabetical order) across four concrete production workloads.

---

## 1. Verified Self-Serve Billing Mechanics (2026-12-13)

| Provider (Alphabetical) | Billing Unit for Amazon | Entry Paid Tier | Mid / Scale Paid Tiers | Failed Request Billing | Key Caveats |
|---|---|---|---|---|---|
| **Apify** (`junglee/amazon-crawler`) | Pay-per-result event + prepaid platform credit | Starter: `$19/mo` (~`$4.00`/1k results) | Scale: `$199/mo` (~`$3.50`/1k); Business: `$999/mo` (~`$3.00`/1k) | Charged per delivered result item | Keyword search returns 20–48 items/page, multiplying per-result fees; 6.2% SP ad coverage & 1/10 reviews in live test |
| **Pangolinfo** | Credits/page (`1` Amazon JSON, `0.75` HTML/MD, `5` Reviews, `2` Google AIO) | Starter: `$19/mo` (9,600 Credits = `$1.98`/1k) | Pro: `$99/mo` (60k = `$1.65`/1k); Expert: `$369/mo` (240k = `$1.54`/1k); Custom down to `$0.38`/1k | **0 Credits** on HTTP errors or schema-invalid responses | Pauses at limit (no auto-overage); 20% off annual; single balance covers Details, SP Ads, Reviews, Google AIO, Alexa/Rufus |
| **ScraperAPI** | Credits/request (**5 Credits** per Amazon structured call; **25** for Google SERP) | Hobby: `$49/mo` (100k Credits = 20,000 AMZ calls) | Startup: `$149/mo` (1M = 200k AMZ); Business: `$299/mo` (3M = 600k AMZ) | Non-200/404 failed calls generally not billed | Hobby/Startup US/EU geo only; `render=true` adds +10 Credits (15/req); **0 SP ads** & **0/10 reviews** in live test |
| **SerpApi** | Flat successful searches/month | Starter: `$25/mo` (1,000 searches = `$25.00`/1k) | Developer: `$75/mo` (5k); Production: `$150/mo` (15k); Big Data: `$275/mo` (30k); Searcher: `$725/mo` (100k) | **0 Credits** on errors or cached hits | Strong SP ad & Google AIO parsing, but **no standalone Amazon Reviews engine**; unused searches do not roll over |

---

## 2. Workload 1A: 100 US ASINs Monitored Every 8 Hours (3x/Day = 9,000 Detail Calls / Month)

| Provider (Alphabetical) | Minimum Self-Serve Tier | Minimum Monthly Bill | Effective Unit Cost / 1k | Utilization & Spare Capacity |
|---|---|---:|---:|---|
| **Apify** | Starter (`$19`) + overage | **~$36/mo** | ~$4.00 | Exceeds `$19` prepaid credit |
| **Pangolinfo** | Starter (9,600 Credits) | **$19/mo** | **$1.98** | **93.8% utilization** (600 spare Credits) |
| **ScraperAPI** | Hobby (100k Credits = 20k AMZ) | **$49/mo** | $2.45 (at full cap) | 11,000 AMZ calls remaining |
| **SerpApi** | Production (15,000 searches) | **$150/mo** | $10.00 | 6,000 searches remaining (Developer caps at 5k) |

## 3. Workload 1B: 500 US ASINs Monitored Every 6 Hours (4x/Day = 60,000 Detail Calls / Month)

| Provider (Alphabetical) | Minimum Self-Serve Tier | Minimum Monthly Bill | Effective Unit Cost / 1k | Notes |
|---|---|---:|---:|---|
| **Apify** | Scale (`$199`) + overage | **~$210/mo** | ~$3.50 | Slightly exceeds `$199` prepaid balance |
| **Pangolinfo** | Professional (60,000 Credits) | **$99/mo** | **$1.65** *(custom from $0.38)* | **100% utilization** (0 wasted Credits) |
| **ScraperAPI** | Startup (1M Credits = 200k AMZ) | **$149/mo** | $0.75 (at full 200k cap) | Hobby caps at 20k AMZ; Startup is US/EU only (no `render=true`) |
| **SerpApi** | Searcher (100,000 searches) | **$725/mo** | $7.25 | Big Data caps at 30,000/mo |

## 4. Workload 2: 100 Keywords x 2/Day for SP Ads / SOV (6,000 Search Pages / Month)

| Provider (Alphabetical) | Live SP Ad Capture (2026-12-12) | Required Tier (6,000 Pages) | Minimum Monthly Bill | Viable for PPC / SOV? |
|---|---|---|---|---|
| **Apify** | 2 ads / 16 kw (6.2%) | Scale+ (~120k–288k items) | $420–$1,000+/mo | **No** (missed 93.8% of kw + per-item billing) |
| **Pangolinfo** | **138 ads (81.2%; 90.0% on 50 kw)** | Starter (9,600 Credits) | **$19/mo** | **Yes** (3,600 spare Credits; 4.72–5.01s p50) |
| **ScraperAPI** | **0 ads (0.0%)** | Hobby (20k AMZ pages) | $49/mo | **No** (`ads` & `is_sponsored` both 0) |
| **SerpApi** | **132 ads (81.2%)** | Production (15,000 searches) | **$150/mo** | **Yes** (Developer caps at 5,000/mo) |

## 5. Workload 3: Composite Stack (Details + SP Ads + Reviews + Google AIO)

Monthly volume: `3,000` ASIN details + `3,000` SP ad keyword searches + `500` Amazon review pages + `500` Google AI Overview queries.

| Provider (Alphabetical) | Details (3,000) | SP Ads (3,000) | Reviews (500) | Google AIO (500) | Single-Vendor Monthly Bill |
|---|---|---|---|---|---|
| **Apify** | Yes | 6.2% coverage | 1/10 ASINs | Separate Actor | **Not single-vendor viable** |
| **Pangolinfo** | 3,000 Credits | 3,000 Credits | 2,500 Credits (5/page) | 1,000 Credits (2/page) | **$19/mo** (9,500 / 9,600 Starter Credits) |
| **ScraperAPI** | Yes | 0% coverage | 0/10 (404 wall) | 12,500 Credits (25/req) | **Not single-vendor viable** |
| **SerpApi** | Yes | Yes | **Unsupported** | Yes | **$150/mo + separate Reviews vendor** |

---

## Reproducing & Updating This Cost Model

All rates above are verified on `2026-12-13` from public vendor pricing pages. If any vendor updates its tier structure or credit multiplier, open an issue or pull request against `pricing-comparison.md` with the source URL and date.
