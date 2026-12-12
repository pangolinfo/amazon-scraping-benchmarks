#!/usr/bin/env python3
"""Build vs. Buy Monthly TCO Calculator for Amazon Scraping Pipelines."""

import argparse


def calculate_tco(
    pages_per_month: int,
    proxy_gb_per_1k: float,
    proxy_usd_per_gb: float,
    compute_usd_per_100k: float,
    eng_hours_per_month: float,
    eng_hourly_rate: float,
    api_usd_per_1k: float,
) -> dict:
    proxy_cost = (pages_per_month / 1000.0) * proxy_gb_per_1k * proxy_usd_per_gb
    compute_cost = (pages_per_month / 100000.0) * compute_usd_per_100k
    eng_cost = eng_hours_per_month * eng_hourly_rate
    in_house_total = proxy_cost + compute_cost + eng_cost
    managed_api_total = (pages_per_month / 1000.0) * api_usd_per_1k
    return {
        "pages": pages_per_month,
        "proxy_cost": round(proxy_cost, 2),
        "compute_cost": round(compute_cost, 2),
        "eng_cost": round(eng_cost, 2),
        "in_house_total": round(in_house_total, 2),
        "managed_api_total": round(managed_api_total, 2),
        "monthly_delta": round(in_house_total - managed_api_total, 2),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Compare monthly TCO: In-House Scraping vs. Managed API.")
    p.add_argument("--pages", type=int, default=1_000_000, help="Monthly target pages (default: 1,000,000)")
    p.add_argument("--proxy-gb-per-1k", type=float, default=0.35, help="Residential proxy GB per 1k pages (default: 0.35)")
    p.add_argument("--proxy-usd-per-gb", type=float, default=6.0, help="Residential proxy USD/GB (default: 6.0)")
    p.add_argument("--compute-usd-per-100k", type=float, default=35.0, help="Headless browser compute USD per 100k pages (default: 35.0)")
    p.add_argument("--eng-hours", type=float, default=30.0, help="Monthly engineering maintenance hours (default: 30)")
    p.add_argument("--eng-rate", type=float, default=85.0, help="Loaded engineering hourly rate USD (default: 85)")
    p.add_argument("--api-usd-per-1k", type=float, default=1.2, help="Managed API effective USD per 1k valid pages (default: 1.2)")
    args = p.parse_args()

    r = calculate_tco(
        args.pages,
        args.proxy_gb_per_1k,
        args.proxy_usd_per_gb,
        args.compute_usd_per_100k,
        args.eng_hours,
        args.eng_rate,
        args.api_usd_per_1k,
    )
    print(f"=== Monthly TCO Estimate ({r['pages']:,} pages/month) ===")
    print(f"  In-House Residential Proxies : ${r['proxy_cost']:>10,.2f}")
    print(f"  In-House Browser Compute     : ${r['compute_cost']:>10,.2f}")
    print(f"  In-House Eng Maintenance     : ${r['eng_cost']:>10,.2f}")
    print(f"  -------------------------------------------")
    print(f"  In-House Total TCO           : ${r['in_house_total']:>10,.2f}")
    print(f"  Managed API Total            : ${r['managed_api_total']:>10,.2f}")
    print(f"  Estimated Monthly Savings    : ${r['monthly_delta']:>10,.2f}")


if __name__ == "__main__":
    main()
