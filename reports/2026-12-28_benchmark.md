# Weekly Live Amazon Scraping Benchmark - 2026-12-28 (N = 200 US ASINs)

> **Run Date:** 2026-12-28 (UTC) · **Endpoint:** `POST https://scrapeapi.pangolinfo.com/api/v1/scrape` (`amzProductDetail`) · **Sample:** `200` verified live US product ASINs across 8 commercial categories and 4 US delivery ZIP codes (`10041`, `90001`, `60601`, `84104`) · **Concurrency:** 6 workers.

## Executive Summary

| Metric | 2026-12-28 Result | Prior Run (2026-12-21) | Baseline (2026-12-12) |
|---|---|---|---|
| **Total Verified ASINs Tested** | 200 | 200 | 200 |
| **First-Attempt Success Rate (0 Retries)** | **185/200 (92.5%)** | 177/200 (88.5%) | 184/200 (92.0%) |
| **Production Success Rate (With 1 Retry)** | **195/200 (97.5%)** | 194/200 (97.0%) | 198/200 (99.0%) |
| **Latency p50 (Median)** | **3.63s** | 7.36s | 7.19s |
| **Latency p90** | **5.16s** | 9.76s | 17.91s |
| **Latency p95** | **6.59s** | 10.58s | 20.15s |
| **Mean Latency** | 4.4s | 7.82s | 9.43s |
| **Avg 12-Field Schema Completeness (Valid Responses)** | **93.6%** | 94.3% | 98.5% |

## Breakdown by Category (8 Categories x 25 ASINs)

| Category | ASINs | 0-Retry Success | With 1 Retry | p50 Latency | p95 Latency | Avg Schema |
|---|---:|---:|---:|---:|---:|---:|
| Electronics & Audio | 25 | 22/25 (88.0%) | **22/25 (88.0%)** | 3.93s | 13.62s | 95.8% |
| Home & Kitchen | 25 | 22/25 (88.0%) | **24/25 (96.0%)** | 3.54s | 27.75s | 91.7% |
| Smart Home & IoT | 25 | 25/25 (100.0%) | **25/25 (100.0%)** | 3.61s | 6.59s | 93.0% |
| Beauty & Personal Care | 25 | 21/25 (84.0%) | **25/25 (100.0%)** | 3.75s | 6.69s | 92.0% |
| Pet Supplies | 25 | 25/25 (100.0%) | **25/25 (100.0%)** | 3.65s | 4.96s | 95.7% |
| Sports & Outdoors | 25 | 23/25 (92.0%) | **25/25 (100.0%)** | 3.49s | 5.17s | 96.7% |
| Toys & Games | 25 | 23/25 (92.0%) | **24/25 (96.0%)** | 3.53s | 5.09s | 88.9% |
| Office & Computers | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 3.64s | 5.05s | 95.0% |

## Breakdown by US Delivery ZIP Code (4 Regions)

| ZIP Code (Region) | ASINs | 0-Retry Success | With 1 Retry | p50 Latency | p95 Latency |
|---|---:|---:|---:|---:|---:|
| 10041 (New York, NY) | 50 | 46/50 (92.0%) | **48/50 (96.0%)** | 3.58s | 5.12s |
| 90001 (Los Angeles, CA) | 50 | 46/50 (92.0%) | **48/50 (96.0%)** | 3.77s | 6.59s |
| 60601 (Chicago, IL) | 50 | 46/50 (92.0%) | **49/50 (98.0%)** | 3.63s | 5.47s |
| 84104 (Salt Lake City, UT) | 50 | 47/50 (94.0%) | **50/50 (100.0%)** | 3.64s | 20.21s |

## Field-by-Field Extraction Hit Rate (Across Valid Responses)

| Commercial Field | Hit Rate (%) | Notes |
|---|---:|---|
| `asin` | **100.0%** | Measured across 195 valid responses |
| `title` | **100.0%** | Measured across 195 valid responses |
| `price` | **97.4%** | Measured across 195 valid responses |
| `star` | **99.0%** | Measured across 195 valid responses |
| `rating_count` | **99.0%** | Measured across 195 valid responses |
| `brand` | **35.4%** | Measured across 195 valid responses |
| `buy_box_seller` | **97.4%** | Measured across 195 valid responses |
| `availability_cart` | **100.0%** | Measured across 195 valid responses |
| `images` | **100.0%** | Measured across 195 valid responses |
| `features_bullets` | **100.0%** | Measured across 195 valid responses |
| `delivery_info` | **100.0%** | Measured across 195 valid responses |
| `bsr_or_variants` | **94.9%** | Measured across 195 valid responses |

## Reproducibility

- Full 200-ASIN cohort: [`datasets/us_200_asins.csv`](../datasets/us_200_asins.csv)
- Prior weekly reports: [`reports/2026-12-21_benchmark.md`](2026-12-21_benchmark.md) · [`reports/2026-12-12_benchmark.md`](2026-12-12_benchmark.md)
- Run this exact benchmark with your own key (Pangolinfo Free Plan includes 60 Free Credits/month, no credit card required): [Amazon Scraper API](https://www.pangolinfo.com/amazon-scraper-api/)
