# WANHE Ad Automation & Compliance Kit · 出海广告自动化与合规预审工具箱

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Live Web Tools](https://img.shields.io/badge/GitHub%20Pages-Live%20Tools-09090b.svg)](https://wanhelove-max.github.io/wanhe-ad-automation-kit/)
[![Platforms](https://img.shields.io/badge/Platforms-Meta%20%7C%20TikTok%20%7C%20Google%20Ads-2563eb.svg)](#)

> **Zero-backend, open-source Performance Marketing Automation & Ad Account Compliance toolkit** built for Cross-Border DTC brands, Shopify sellers, and Media Buyers running **Meta Ads (Facebook/Instagram), TikTok Ads, and Google Ads**.  
> 面向跨境独立站、DTC 品牌与出海优化师的开源 **广告自动化脚本 + ROAS/TCO 测算 + 18 项开户/GMC 合规自检 + 广告文案违禁词检测 + AI Agent 投放审查提示词库**。

🔗 **在线免安装工具（GitHub Pages 纯本地运行，零数据上传）**: https://wanhelove-max.github.io/wanhe-ad-automation-kit/  
🌐 **WANHE AI 官网（企业广告户极速开户 / 防封软路由家宽 / WANHE Studio 素材画布）**: https://ai.wanhe.info/ad-accounts/ · https://wanhe.info

---

## ✨ What's Inside / 核心模块一览

| Module | Type | Purpose / 解决什么痛点 |
| :--- | :---: | :--- |
| **`docs/index.html`** | Interactive Web App (GitHub Pages) | **4 合 1 浏览器端零上传工具**：① 盈亏平衡 ROAS 与代理户 TCO 对比计算器；② 18 项独立站 / GMC / Meta 开户合规自检（支持导出 Markdown 预审单）；③ 中英广告文案防拒审违禁词 Linter；④ 标准化广告命名与 UTM 批量生成器 |
| **`scripts/roas_watchdog.py`** | Python CLI Automation | 零依赖 Python 广告报表自动化巡检脚本：读取 Meta / TikTok / Google 导出的 CSV 数据，自动标记**亏损烧钱组（Kill Candidates）**与**高 ROI 扩量组（Scale Winners）**，输出日报 Markdown / JSON（预留飞书/Slack/企微 Webhook 告警钩子） |
| **`scripts/utm_batch_csv.py`** | Python CLI Automation | 批量读取素材/落地页 CSV，按统一 Media Buyer 命名规范自动生成带 UTM 追踪参数的投放链接表 |
| **`templates/ai-ad-agent-prompts.md`** | AI Agent / MCP Playbook | 适配 Claude Code / Cursor / ChatGPT / Meta Ads MCP 的每日广告巡检、拒审申诉与创意迭代提示词模板 |
| **`guides/meta-tiktok-ad-rejection-sop.md`** | Open Playbook | 2026 Meta / TikTok / Google GMC 常见拒审代码排查、Pixel + CAPI 去重核对与企业广告户提速指南 |

---

## 🚀 Quick Start / 快速上手

### 1. 直接在线使用交互工具（无需安装任何环境）
打开 **[WANHE Ad Automation Web Tools](https://wanhelove-max.github.io/wanhe-ad-automation-kit/)**，全部计算在浏览器本地完成：
- **测算盈亏平衡 ROAS & 广告户综合费率（TCO）**
- **送审前 18 项合规打分 + 一键导出预审报告（Markdown）**
- **发广告前秒查中英高危拒审词（夸张承诺 / 医疗暗示 / 个人痛点直指）**
- **一键生成标准化 Campaign 命名 + UTM 追踪链接**

### 2. 运行 Python 广告自动化巡检脚本（零第三方依赖）

```bash
git clone https://github.com/wanhelove-max/wanhe-ad-automation-kit.git
cd wanhe-ad-automation-kit

# 1) 自动分析广告 CSV，输出亏损止损清单 + 高 ROAS 扩量清单
python scripts/roas_watchdog.py --csv examples/sample_ads_report.csv --breakeven-roas 2.2 --target-roas 3.0 --min-spend 50

# 2) 批量生成标准化 UTM 追踪链接 CSV
python scripts/utm_batch_csv.py --input examples/sample_utm_input.csv --output utm_ready.csv
```

---

## 📊 Agency Ad Account TCO Benchmark / 广告开户模式对比

| Mode / 模式 | Typical Approval Time | Platform Stability | Hidden Cost / 隐性成本 | Best For |
| :--- | :---: | :---: | :---: | :--- |
| **Self-Serve Personal Account (个人自助户)** | Instant (High Ban Risk) | Low — Low spend caps & sudden bans | Wasted warmup & lost pixel data | Small personal tests |
| **Overseas Monthly Retainer Agency** | 1–3 days | High | \$299–\$1,995/mo flat fee or 4–6% top-up | High-spend overseas teams |
| **Managed Fast-Track Agency Account (专人极速托管企业户)** | **1–2 business days** (vs 7–10d official queue) | **Very High** — Whitelisted BM & priority appeals | **$0 opening & fast-track fee** for compliant stores | Scaling Shopify / TikTok Shop / DTC brands |

---

## 🔗 Related Open-Source Ecosystem by WANHE AI

- 🛠️ **[wanhe-ad-automation-kit](https://github.com/wanhelove-max/wanhe-ad-automation-kit)** — Meta/TikTok/Google Ads Automation, ROAS Watchdog & Compliance Kit ([Live Tools](https://wanhelove-max.github.io/wanhe-ad-automation-kit/))
- 🛡️ **[wanhe-global-ops-env-kit](https://github.com/wanhelove-max/wanhe-global-ops-env-kit)** — Cross-Border Account & Network Safety Auditor for Claude, WhatsApp & TikTok ([Live Tools](https://wanhelove-max.github.io/wanhe-global-ops-env-kit/))
- 🔐 **[wanhe-offline-2fa-vault](https://github.com/wanhelove-max/wanhe-offline-2fa-vault)** — Zero-Network Offline RFC 6238 TOTP 2FA Generator & Credential Parser ([Live Tools](https://wanhelove-max.github.io/wanhe-offline-2fa-vault/))
- 📘 **[wanhe-ai-subscription-guide](https://github.com/wanhelove-max/wanhe-ai-subscription-guide)** — 2026 AI Subscription Selection, Stripe Decline & Anti-Ban Handbook
- 🎨 **[WANHE Studio](https://wanhe.info)** — Node-based AI Creative Canvas & 26+ E-Commerce Ad Visual Tools

---

## License
Released under the [MIT License](LICENSE). Contributions, PRs, and new platform policy rules are welcome!
