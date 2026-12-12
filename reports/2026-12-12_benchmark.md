# Weekly Live Amazon Scraping Benchmark — 2026-12-12 (N = 200 US ASINs)

> **Run Date:** 2026-12-12 (UTC) · **Endpoint:** `POST https://scrapeapi.pangolinfo.com/api/v1/scrape` (`amzProductDetail`) · **Sample:** `200` verified live US product ASINs across 8 commercial categories and 4 US delivery ZIP codes (`10041`, `90001`, `60601`, `84104`) · **Concurrency:** 6 workers.

## Executive Summary

| Metric | Measured Result |
|---|---|
| **Total Verified ASINs Tested** | 200 |
| **First-Attempt Success Rate (0 Retries)** | **184/200 (92.0%)** |
| **Production Success Rate (With 1 Retry)** | **198/200 (99.0%)** |
| **Latency p50 (Median)** | **7.19s** |
| **Latency p90** | **17.91s** |
| **Latency p95** | **20.15s** |
| **Mean Latency** | 9.43s |
| **Avg 12-Field Schema Completeness (Valid Responses)** | **98.5%** |

## Breakdown by Category (8 Categories x 25 ASINs)

| Category | ASINs | 0-Retry Success | With 1 Retry | p50 Latency | p95 Latency | Avg Schema |
|---|---:|---:|---:|---:|---:|---:|
| Electronics & Audio | 25 | 19/25 (76.0%) | **24/25 (96.0%)** | 9.9s | 22.5s | 99.3% |
| Home & Kitchen | 25 | 22/25 (88.0%) | **24/25 (96.0%)** | 8.68s | 24.43s | 100.0% |
| Smart Home & IoT | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 6.33s | 17.21s | 97.3% |
| Beauty & Personal Care | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 7.87s | 18.67s | 93.0% |
| Pet Supplies | 25 | 23/25 (92.0%) | **25/25 (100.0%)** | 7.66s | 17.34s | 100.0% |
| Sports & Outdoors | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 6.6s | 17.21s | 100.0% |
| Toys & Games | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 6.63s | 23.16s | 99.7% |
| Office & Computers | 25 | 24/25 (96.0%) | **25/25 (100.0%)** | 7.69s | 18.7s | 99.0% |

## Breakdown by US Delivery ZIP Code (4 Regions)

| ZIP Code (Region) | ASINs | 0-Retry Success | With 1 Retry | p50 Latency | p95 Latency |
|---|---:|---:|---:|---:|---:|
| 10041 (New York, NY) | 50 | 49/50 (98.0%) | **50/50 (100.0%)** | 6.63s | 11.78s |
| 90001 (Los Angeles, CA) | 50 | 44/50 (88.0%) | **49/50 (98.0%)** | 7.19s | 20.62s |
| 60601 (Chicago, IL) | 50 | 47/50 (94.0%) | **49/50 (98.0%)** | 7.04s | 18.85s |
| 84104 (Salt Lake City, UT) | 50 | 44/50 (88.0%) | **50/50 (100.0%)** | 9.38s | 24.43s |

## Field-by-Field Extraction Hit Rate (Across Valid Responses)

| Commercial Field | Hit Rate (%) | Notes |
|---|---:|---|
| `asin` | **100.0%** | Measured across 198 valid responses |
| `title` | **100.0%** | Measured across 198 valid responses |
| `price` | **99.5%** | Measured across 198 valid responses |
| `star` | **98.5%** | Measured across 198 valid responses |
| `rating_count` | **98.5%** | Measured across 198 valid responses |
| `brand` | **86.9%** | Measured across 198 valid responses |
| `buy_box_seller` | **99.5%** | Measured across 198 valid responses |
| `availability_cart` | **100.0%** | Measured across 198 valid responses |
| `images` | **100.0%** | Measured across 198 valid responses |
| `features_bullets` | **99.5%** | Measured across 198 valid responses |
| `delivery_info` | **100.0%** | Measured across 198 valid responses |
| `bsr_or_variants` | **100.0%** | Measured across 198 valid responses |

## Reproducibility

- Full 200-ASIN cohort: [`datasets/us_200_asins.csv`](../datasets/us_200_asins.csv)
- Run this exact benchmark with your own key (Pangolinfo Free Plan includes 60 Free Credits/month, no credit card required): [Amazon Scraper API](https://www.pangolinfo.com/amazon-scraper-api/)
