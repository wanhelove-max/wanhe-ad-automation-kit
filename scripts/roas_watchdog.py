#!/usr/bin/env python3
"""
WANHE Ad Automation Kit - Multi-Platform ROAS & CPA Watchdog CLI
-----------------------------------------------------------------
Zero-dependency Python automation script that audits exported Meta Ads,
TikTok Ads, or Google Ads CSV reports and classifies every campaign/ad set into:
  - SCALE_WINNER: High ROAS & healthy CTR ready for budget increase
  - KILL_OR_PAUSE: Spend above threshold with ROAS below breakeven
  - WATCH_OPTIMIZE: Needs creative refresh or landing page check

Usage:
  python scripts/roas_watchdog.py --csv examples/sample_ads_report.csv \
      --breakeven-roas 2.2 --target-roas 3.0 --min-spend 50 --json
"""

import argparse
import csv
import json
import sys
from pathlib import Path


def parse_float(val: str) -> float:
    cleaned = (val or "0").replace("$", "").replace("¥", "").replace(",", "").replace("%", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def analyze_report(csv_path: Path, breakeven_roas: float, target_roas: float, min_spend: float, min_ctr: float):
    winners, kills, watches = [], [], []
    total_spend = 0.0
    total_rev = 0.0
    total_conv = 0.0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("campaign") or row.get("adset") or row.get("name") or "Unnamed"
            platform = row.get("platform") or "Ads"
            spend = parse_float(row.get("spend", "0"))
            revenue = parse_float(row.get("revenue", "0"))
            impressions = parse_float(row.get("impressions", "0"))
            clicks = parse_float(row.get("clicks", "0"))
            conversions = parse_float(row.get("conversions", "0"))

            total_spend += spend
            total_rev += revenue
            total_conv += conversions

            roas = (revenue / spend) if spend > 0 else 0.0
            ctr = (clicks / impressions * 100.0) if impressions > 0 else 0.0
            cpa = (spend / conversions) if conversions > 0 else None

            item = {
                "platform": platform,
                "campaign": name,
                "spend": round(spend, 2),
                "revenue": round(revenue, 2),
                "roas": round(roas, 2),
                "ctr_pct": round(ctr, 2),
                "conversions": int(conversions),
                "cpa": round(cpa, 2) if cpa is not None else None,
            }

            if spend >= min_spend and roas < breakeven_roas:
                item["action"] = f"PAUSE / CUT BUDGET (ROAS {roas:.2f} < breakeven {breakeven_roas:.2f})"
                kills.append(item)
            elif spend >= min_spend and roas >= target_roas and ctr >= min_ctr:
                item["action"] = f"SCALE +20% BUDGET (ROAS {roas:.2f} >= target {target_roas:.2f}, CTR {ctr:.2f}%)"
                winners.append(item)
            else:
                reason = "Low CTR — refresh ad creative/hook" if ctr < min_ctr and impressions > 500 else "Monitor spend & conversion trend"
                item["action"] = f"WATCH ({reason})"
                watches.append(item)

    blended_roas = (total_rev / total_spend) if total_spend > 0 else 0.0
    return {
        "summary": {
            "total_spend": round(total_spend, 2),
            "total_revenue": round(total_rev, 2),
            "blended_roas": round(blended_roas, 2),
            "total_conversions": int(total_conv),
            "winners_count": len(winners),
            "kills_count": len(kills),
            "watches_count": len(watches),
        },
        "scale_winners": sorted(winners, key=lambda x: x["roas"], reverse=True),
        "kill_candidates": sorted(kills, key=lambda x: x["spend"], reverse=True),
        "watch_list": watches,
    }


def render_markdown(res: dict) -> str:
    s = res["summary"]
    lines = [
        "# Daily Ad Automation Watchdog Report",
        "",
        f"- **Total Spend**: ${s['total_spend']:,.2f} | **Total Revenue**: ${s['total_revenue']:,.2f} | **Blended ROAS**: `{s['blended_roas']:.2f}x` | **Conversions**: {s['total_conversions']}",
        f"- **Scale Winners**: {s['winners_count']} | **Kill / Pause Candidates**: {s['kills_count']} | **Watch List**: {s['watches_count']}",
        "",
        "## 🔴 Kill / Pause Candidates (Below Breakeven ROAS)",
    ]
    if not res["kill_candidates"]:
        lines.append("- None 🎉")
    for k in res["kill_candidates"]:
        lines.append(f"- **[{k['platform']}] {k['campaign']}** — Spend `${k['spend']}` | Rev `${k['revenue']}` | ROAS `{k['roas']}x` | CTR `{k['ctr_pct']}%` → _{k['action']}_")

    lines.append("")
    lines.append("## 🟢 Scale Winners (High ROAS + Strong CTR)")
    if not res["scale_winners"]:
        lines.append("- None yet")
    for w in res["scale_winners"]:
        lines.append(f"- **[{w['platform']}] {w['campaign']}** — Spend `${w['spend']}` | Rev `${w['revenue']}` | ROAS `{w['roas']}x` | CTR `{w['ctr_pct']}%` → _{w['action']}_")

    lines.append("")
    lines.append("## 🟡 Watch / Creative Refresh Queue")
    for wa in res["watch_list"]:
        lines.append(f"- **[{wa['platform']}] {wa['campaign']}** — Spend `${wa['spend']}` | ROAS `{wa['roas']}x` | CTR `{wa['ctr_pct']}%` → _{wa['action']}_")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Multi-Platform Ads ROAS & CPA Watchdog")
    parser.add_argument("--csv", required=True, help="Path to exported ads CSV")
    parser.add_argument("--breakeven-roas", type=float, default=2.0, help="Minimum breakeven ROAS")
    parser.add_argument("--target-roas", type=float, default=3.0, help="Target scaling ROAS")
    parser.add_argument("--min-spend", type=float, default=50.0, help="Minimum spend before trigger")
    parser.add_argument("--min-ctr", type=float, default=1.2, help="Minimum CTR%% for scale winners")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON instead of Markdown")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"Error: CSV file not found: {csv_path}", file=sys.stderr)
        sys.exit(1)

    result = analyze_report(csv_path, args.breakeven_roas, args.target_roas, args.min_spend, args.min_ctr)
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(result))


if __name__ == "__main__":
    main()
