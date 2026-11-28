#!/usr/bin/env python3
"""
WANHE Ad Automation Kit - Batch Campaign Naming & UTM Builder
-------------------------------------------------------------
Reads an input CSV (url,platform,objective,country,product,creative_tag) and
writes standardized Media Buyer campaign names + properly encoded UTM URLs.
"""

import argparse
import csv
from pathlib import Path
from urllib.parse import urlencode, urlparse, urlunparse, parse_qsl

PLATFORM_MAP = {
    "meta": ("facebook", "paid_social"),
    "facebook": ("facebook", "paid_social"),
    "instagram": ("instagram", "paid_social"),
    "tiktok": ("tiktok", "paid_social"),
    "google": ("google", "cpc"),
    "youtube": ("youtube", "paid_video"),
    "x": ("twitter", "paid_social"),
}


def build_utm_url(base_url: str, source: str, medium: str, campaign: str, content: str) -> str:
    parsed = urlparse(base_url.strip())
    q = dict(parse_qsl(parsed.query))
    q.update({
        "utm_source": source,
        "utm_medium": medium,
        "utm_campaign": campaign,
        "utm_content": content,
    })
    return urlunparse(parsed._replace(query=urlencode(q)))


def main():
    p = argparse.ArgumentParser(description="Batch generate standardized ad campaign names and UTM URLs")
    p.add_argument("--input", required=True, help="Input CSV path")
    p.add_argument("--output", required=True, help="Output CSV path")
    args = p.parse_args()

    rows_out = []
    with Path(args.input).open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            plat = (row.get("platform") or "meta").strip().lower()
            src, med = PLATFORM_MAP.get(plat, (plat, "paid"))
            obj = (row.get("objective") or "CONV").strip().upper()
            country = (row.get("country") or "US").strip().upper()
            product = (row.get("product") or "SKU01").strip().replace(" ", "_")
            creative = (row.get("creative_tag") or "UGC_V1").strip().replace(" ", "_")
            campaign_name = f"{country}_{plat.upper()}_{obj}_{product}"
            tagged_url = build_utm_url(row["url"], src, med, campaign_name, creative)
            rows_out.append({
                "campaign_name": campaign_name,
                "utm_source": src,
                "utm_medium": med,
                "utm_content": creative,
                "final_url": tagged_url,
            })

    with Path(args.output).open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=["campaign_name", "utm_source", "utm_medium", "utm_content", "final_url"])
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Generated {len(rows_out)} standardized UTM tracking URLs -> {args.output}")


if __name__ == "__main__":
    main()
