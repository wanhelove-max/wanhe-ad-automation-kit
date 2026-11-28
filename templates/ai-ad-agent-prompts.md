# AI Ad Automation & MCP Agent Prompts · 广告自动化巡检与创意优化提示词库

Designed for **Claude Code**, **Cursor**, **ChatGPT**, or any **Meta Ads MCP / TikTok Ads MCP / Google Ads API** agent workflow.

---

## 1. Daily Paid-Media Watchdog Audit Prompt (每日投放异常巡检)

```text
You are a senior DTC Performance Marketing Director auditing today's Meta, TikTok, and Google Ads report.
Given the metrics below (Spend, Revenue, ROAS, CTR, CPC, Add-to-Cart, Conversions) and our Breakeven ROAS = {{BREAKEVEN_ROAS}}, Target ROAS = {{TARGET_ROAS}}:
1. Flag every campaign/ad set spending >= ${{MIN_SPEND}} with ROAS < {{BREAKEVEN_ROAS}} and diagnose whether the bottleneck is Creative Hook (CTR < 1.2%), Landing Page (high CTR but low ATC/CVR), or CPM Inflation.
2. Identify Scale Winners (ROAS >= {{TARGET_ROAS}} and CTR >= 1.5%) and recommend safe vertical (+20% daily) vs horizontal duplication steps.
3. Output a concise Markdown action checklist ordered by highest dollar impact first.
```

## 2. Pre-Launch Ad Policy Compliance Review Prompt (发广告前防拒审预检)

```text
Audit the following ad primary text, headline, and landing page copy against Meta Advertising Standards, TikTok Ad Policies, and Google Merchant Center Misrepresentation rules:
- Flag any direct personal attribute callouts ("Are you overweight / broke / stressed?").
- Flag absolute or unverified claims ("100% guaranteed", "cures in 3 days", "World's #1").
- Flag misleading urgency (fake countdown timers) or missing policy links (Refund / Shipping / Privacy / Contact).
For every flagged line, rewrite it into a compliant, high-converting benefit-driven alternative using PAS / FABE structure.
```

## 3. Winning Creative Iteration Prompt (爆款素材批量变体拆解)

```text
Analyze our top-performing ad creative below (CTR: {{CTR}}%, ROAS: {{ROAS}}x):
- Break down its 0–3s Visual Hook, 3–12s Pain-Point Proof, and CTA.
- Generate 5 fresh 3-second scroll-stopping hook variations + 3 static comparison image briefs ready for batch visual production (e.g., in WANHE Studio / Midjourney / Flux).
```
