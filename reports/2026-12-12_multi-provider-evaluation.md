# Multi-Provider Amazon Scraping & SP Ad Capture Evaluation — 2026-12-12

> **Run Date:** 2026-12-12 (UTC) · **Order:** Strictly alphabetical (`Apify`, `Bright Data`, `Canopy API`, `HasData`, `Pangolinfo`, `ScraperAPI`, `SerpApi`)
> **Test Scope:**
> 1. **Developer Onboarding & Free-Tier Reality Audit** across 7 Amazon scraping / SERP API providers using fresh developer accounts.
> 2. **Part A — Amazon Product Detail Extraction:** `N = 24` stratified US ASINs (3 per category across 8 categories from [`datasets/us_200_asins.csv`](../datasets/us_200_asins.csv)).
> 3. **Part B — Amazon Keyword SERP & Sponsored Product (SP) Ad Capture:** `N = 16` competitive US shopping keywords (2 per category across 8 categories).
>
> **Fairness & Methodology Notes:** All benchmarked providers were evaluated on the exact same 24 ASINs and 16 keywords on 2026-12-12 using official free-tier developer accounts. Real-time REST APIs (`Pangolinfo`, `ScraperAPI`, `SerpApi`) ran with 4 concurrent workers and 1 retry on transient failure. `Apify` (`junglee/Amazon-crawler`) ran as a single batched Actor for Part A (so Actor cold-start overhead was not penalized 24 times) and as a full asynchronous Actor run (`344.6s`, `SUCCEEDED`, 320 items) for Part B, verifying its nested `categoryPageData.isSponsored` boolean field.

**Full Write-Up & Testing Environment:** [Read the original article on Pangolinfo Blog](https://www.pangolinfo.com/amazon-scraping-api-benchmark/) ([中文全文](https://www.pangolinfo.com/zh/amazon-scraping-api-benchmark-zh/))

---

## 1. Developer Onboarding & Free-Tier Reality Audit (7 Providers)

Before running a single API call, we attempted to register fresh free-tier developer accounts across 7 well-known Amazon scraping and SERP API providers on 2026-12-12. **Only 4 of 7 providers allowed genuine card-free self-serve testing.**

| Provider (Alphabetical) | Advertised Free Tier | Card / Checkout Required? | Status (2026-12-12) | Observed Onboarding & Testing Reality |
|---|---|---|---|---|
| **Apify** | `$5/month` Free Plan | No | **Passed** | Smooth Google sign-in; 90-day API token generated cleanly; `junglee/Amazon-crawler` executed both Part A (21.2s) and Part B async (344.6s). |
| **Bright Data** | Free trial advertised | Yes (`$10` min top-up) | **Blocked** | Freshly registered account was immediately placed in `Suspended by system` status with `$0` balance. Attempting the `$10` minimum deposit encountered repeated payment gateway errors, preventing any API testing. |
| **Canopy API** | `100 requests/month` (Hobby) | Stripe Checkout | **Gated** | Google sign-in succeeded, but accessing `/dashboard` forced a redirect to `/subscribe` -> `checkout.stripe.com`. Could not obtain a card-free API key without completing Stripe Checkout. |
| **HasData** | `$0/month` Free Tier | No | **Server Error** | Google sign-in returned a server-side error: `"Can't load workspaces — Something went wrong on our side. Try again, and contact support if it keeps happening."` Reloading rendered a blank page (`t.hasdata.com/id` failed). |
| **Pangolinfo** | `60 Credits/month` Free | No | **Passed** | Instant API key; real-time REST endpoints (`amzProductDetail`, `amzKeyword`) with US ZIP targeting (`10041`) completed 40/40 requests. |
| **ScraperAPI** | `1,000 Credits/month` Free | No | **Passed** | Smooth Google sign-in; API key immediately available (`5 credits/request` for Amazon structured endpoints = 200 requests/month); completed 40/40 requests. |
| **SerpApi** | `250 Searches/month` Free | No | **Passed** | Smooth Google sign-in; Private API Key immediately available; both `engine=amazon_product` and `engine=amazon` active on Free Plan; completed 40/40 requests. |

---

## 2. Part A: Amazon Product Detail Extraction (N = 24 Stratified US ASINs)

Evaluated across 10 core e-commerce fields (`asin`, `title`, `price`, `rating`, `reviews_count`, `brand`, `stock/availability`, `images`, `bullet_features`, `categories/breadcrumbs`):

| Provider (Alphabetical) | Architecture | Success Rate | Median Latency (p50) | p95 Latency | 10-Field Schema Completeness |
|---|---|---:|---:|---:|---:|
| **Apify** (`junglee/Amazon-crawler`) | Batched Actor | **24/24 (100.0%)** | 0.88s/ASIN *(21.2s total batch)* | N/A (batched) | **97.5%** |
| **Pangolinfo** (`amzProductDetail`) | Real-Time REST API | **24/24 (100.0%)** | **7.25s** | **17.96s** | **95.8%** |
| **ScraperAPI** (`structured/amazon/product`) | Real-Time REST API | **24/24 (100.0%)** | **4.35s** | **14.76s** | **95.8%** |
| **SerpApi** (`amazon_product`) | Real-Time REST API | **24/24 (100.0%)** | **9.45s** | **16.13s** | **91.7%** |

**Objective Part A Observations:**
- All 4 testable providers delivered **100.0% (24/24)** product-page retrieval reliability.
- **ScraperAPI** was the fastest real-time REST endpoint (`p50 = 4.35s`, `p95 = 14.76s`), followed by **Pangolinfo** (`p50 = 7.25s`) and **SerpApi** (`p50 = 9.45s`).
- **Apify** achieved the highest 10-field schema completeness (`97.5%`) and fastest amortized batch throughput (`21.2s` for all 24 ASINs = `0.88s/ASIN`), though its batched Actor model is designed for scheduled bulk crawls rather than sub-5s single-ASIN lookups.
- **Pangolinfo** and **ScraperAPI** tied on real-time REST schema completeness (`95.8%`), outperforming **SerpApi** (`91.7%`).

---

## 3. Part B: Amazon Keyword SERP & Sponsored Product (SP) Ad Capture (N = 16 US Keywords)

Evaluated across 16 competitive US shopping keywords (`wireless earbuds`, `usb c charger`, `coffee maker`, `air fryer`, `security camera`, `smart plug`, `vitamin c serum`, `hair dryer`, `dog bed`, `cat litter`, `yoga mat`, `running shoes`, `lego sets`, `board games`, `ergonomic office chair`, `standing desk`). Every provider's explicit sponsored flag was inspected (`categoryPageData.isSponsored`, `sponsored`, `ads`).

| Provider (Alphabetical) | SERP Success | Avg Items / Keyword | Total SP Ads Captured | Avg SP Ads / Keyword | Keywords with >= 1 SP Ad |
|---|---:|---:|---:|---:|---:|
| **Apify** (`junglee/Amazon-crawler`, async `344.6s`) | **16/16 (100%)** | 20.0 | **2** | **0.12** | **1/16 (6.2%)** |
| **Pangolinfo** (`amzKeyword`, REST, `p50=5.01s`) | **16/16 (100%)** | **48.6** | **138** | **8.62** | **13/16 (81.2%)** |
| **ScraperAPI** (`structured/amazon/search`, REST) | **16/16 (100%)** | 47.1 | **0** | **0.00** | **0/16 (0.0%)** |
| **SerpApi** (`engine=amazon`, REST) | **16/16 (100%)** | 48.2 | **132** | **8.25** | **13/16 (81.2%)** |

**Objective Part B Observations:**
- **Massive Divergence in SP Ad Capture:** Even though all 4 providers achieved `16/16 (100%)` keyword SERP success on the exact same 16 keywords, Sponsored Product (SP) ad extraction split sharply into two tiers:
  - **High-Fidelity SP Ad Parsers:** **Pangolinfo** captured **138 SP ads** (`8.62/keyword`, `81.2%` keyword coverage, `p50 = 5.01s`) and **SerpApi** captured **132 SP ads** (`8.25/keyword`, `81.2%` keyword coverage).
  - **Low-SP Generic Scrapers:** **Apify** (given full async completion over `344.6s`, checking `categoryPageData.isSponsored`) captured only **2 SP ads** (`0.12/keyword`, `6.2%` coverage — both on `wireless earbuds`), and **ScraperAPI** returned `0` explicit `ads`/`is_sponsored` flags across the 16 aligned keywords despite returning `47.1` items/keyword.
- **Practical Engineering Trade-Off:** Teams building PPC Share-of-Voice (SOV) or ad-intelligence pipelines need dedicated SERP ad parsing (`Pangolinfo` or `SerpApi`). Between those two, **Pangolinfo** edged out **SerpApi** on SP ads (`138` vs `132`), Product Detail latency (`7.25s` vs `9.45s`), and Product Detail 10-field schema completeness (`95.8%` vs `91.7%`), while **ScraperAPI** led on single-ASIN Product Detail speed (`4.35s`) and **Apify** led on batched Product Detail schema completeness (`97.5%`).

---

## 4. Large-Sample Pangolinfo Production Stress Test (Removing Small-Sample Variance)

Because peer free tiers cap cross-provider monthly runs at ~40 requests per provider, we also ran larger-cohort production stress tests on **Pangolinfo** on 2026-12-12 to verify statistical stability at scale:

| Benchmark Scope (Pangolinfo) | Sample Size | Success Rate | Median Latency (p50) | p95 Latency | Key Quality Metric |
|---|---:|---:|---:|---:|---|
| **Product Detail** (`amzProductDetail`, [`us_200_asins.csv`](../datasets/us_200_asins.csv)) | `200` US ASINs | **198/200 (99.0%)** *(1 retry)* | **7.19s** | 20.15s | **98.5%** 12-field schema completeness |
| **Keyword SERP & SP Ads** (`amzKeyword`, US ZIP `10041`) | `50` US Keywords | **50/50 (100.0%)** | **4.72s** | 11.02s | **438 SP ads** (`8.76`/kw), **45/50 (90.0%)** keywords with >= 1 SP ad |

---

## 5. Sustainable Monthly Re-Test Cadence

All 4 working providers renew free-tier quotas monthly without requiring a credit card (`Apify: $5/mo`, `Pangolinfo: 60 Credits/mo`, `ScraperAPI: 1,000 Credits/mo`, `SerpApi: 250 Searches/mo`), enabling this 4-provider head-to-head benchmark to be re-run transparently every month. `Bright Data`, `Canopy API`, and `HasData` will be re-checked for onboarding fixes and included in future monthly runs if card-free access becomes operational.

## 6. Reproducibility

- ASIN Cohort: [`datasets/us_200_asins.csv`](../datasets/us_200_asins.csv) (first 3 ASINs per category)
- Open-source validator & TCO calculator: [`pangolinfo/amazon-scraping-benchmarks`](https://github.com/pangolinfo/amazon-scraping-benchmarks)
