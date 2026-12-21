# Weekly Live Amazon Scraping Benchmark - 2026-12-21 (N = 200 US ASINs)

> **Run Date:** 2026-12-21 (UTC) · **Endpoint:** `POST https://scrapeapi.pangolinfo.com/api/v1/scrape` (`amzProductDetail`) · **Sample:** `200` verified live US product ASINs across 8 commercial categories and 4 US delivery ZIP codes (`10041`, `90001`, `60601`, `84104`) · **Concurrency:** 6 workers.

## Executive Summary

| Metric | 2026-12-21 Result | Prior Run (2026-12-12) |
|---|---|---|
| **Total Verified ASINs Tested** | 200 | 200 |
| **First-Attempt Success Rate (0 Retries)** | **177/200 (88.5%)** | 184/200 (92.0%) |
| **Production Success Rate (With 1 Retry)** | **194/200 (97.0%)** | 198/200 (99.0%) |
| **Latency p50 (Median)** | **7.36s** | 7.19s |
| **Latency p90** | **9.76s** | 17.91s |
| **Latency p95** | **10.58s** | 20.15s |
| **Mean Latency** | 7.82s | 9.43s |
| **Avg 12-Field Schema Completeness (Valid Responses)** | **94.3%** | 98.5% |

## Breakdown by Category (8 Categories x 25 ASINs)

| Category | ASINs | 0-Retry Success | With 1 Retry | p50 Latency | p95 Latency | Avg Schema |
|---|---:|---:|---:|---:|---:|---:|
| Electronics & Audio | 25 | 22/25 (88.0%) | **22/25 (88.0%)** | 7.21s | 10.81s | 95.5% |
| Home & Kitchen | 25 | 23/25 (92.0%) | **25/25 (100.0%)** | 8.15s | 11.2s | 93.7% |
| Smart Home & IoT | 25 | 25/25 (100.0%) | **25/25 (100.0%)** | 7.29s | 9.29s | 95.7% |
| Beauty & Personal Care | 25 | 20/25 (80.0%) | **24/25 (96.0%)** | 7.96s | 12.09s | 92.0% |
| Pet Supplies | 25 | 18/25 (72.0%) | **25/25 (100.0%)** | 7.43s | 10.38s | 96.7% |
| Sports & Outdoors | 25 | 25/25 (100.0%) | **25/25 (100.0%)** | 7.34s | 11.11s | 96.3% |
| Toys & Games | 25 | 20/25 (80.0%) | **23/25 (92.0%)** | 7.11s | 9.17s | 88.0% |
| Office & Computers | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 7.26s | 9.57s | 96.3% |

## Breakdown by US Delivery ZIP Code (4 Regions)

| ZIP Code (Region) | ASINs | 0-Retry Success | With 1 Retry | p50 Latency | p95 Latency |
|---|---:|---:|---:|---:|---:|
| 10041 (New York, NY) | 50 | 45/50 (90.0%) | **49/50 (98.0%)** | 7.34s | 9.55s |
| 90001 (Los Angeles, CA) | 50 | 43/50 (86.0%) | **48/50 (96.0%)** | 7.88s | 11.47s |
| 60601 (Chicago, IL) | 50 | 44/50 (88.0%) | **49/50 (98.0%)** | 7.2s | 10.58s |
| 84104 (Salt Lake City, UT) | 50 | 45/50 (90.0%) | **48/50 (96.0%)** | 7.43s | 11.11s |

## Field-by-Field Extraction Hit Rate (Across Valid Responses)

| Commercial Field | Hit Rate (%) | Notes |
|---|---:|---|
| `asin` | **100.0%** | Measured across 194 valid responses |
| `title` | **100.0%** | Measured across 194 valid responses |
| `price` | **97.4%** | Measured across 194 valid responses |
| `star` | **99.0%** | Measured across 194 valid responses |
| `rating_count` | **99.0%** | Measured across 194 valid responses |
| `brand` | **44.3%** | Measured across 194 valid responses |
| `buy_box_seller` | **97.4%** | Measured across 194 valid responses |
| `availability_cart` | **100.0%** | Measured across 194 valid responses |
| `images` | **100.0%** | Measured across 194 valid responses |
| `features_bullets` | **100.0%** | Measured across 194 valid responses |
| `delivery_info` | **100.0%** | Measured across 194 valid responses |
| `bsr_or_variants` | **94.8%** | Measured across 194 valid responses |

## Reproducibility

- Full 200-ASIN cohort: [`datasets/us_200_asins.csv`](../datasets/us_200_asins.csv)
- Prior weekly report: [`reports/2026-12-12_benchmark.md`](2026-12-12_benchmark.md)
- Run this exact benchmark with your own key (Pangolinfo Free Plan includes 60 Free Credits/month, no credit card required): [Amazon Scraper API](https://www.pangolinfo.com/amazon-scraper-api/)
