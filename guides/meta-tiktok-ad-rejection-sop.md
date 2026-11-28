# 2026 Meta / TikTok / Google Ads Rejection & Pixel Compliance Playbook
> 跨境出海企业广告户拒审排查、独立站合规预审与 Pixel / CAPI 数据去重实战手册（WANHE AI 开源维护）

## 1. Top 3 Causes of Ad Rejections & Account Restrictions (90% 封户与拒审根因)

1. **Landing Page Compliance Violations (落地页违规 — 占拒审 70%+)**
   - Missing or vague **Refund & Return Policy**, **Shipping Policy**, **Privacy Policy**, or **Contact Us** (must include reachable domain email & clear business identity).
   - Fake scarcity countdown timers, broken checkout links, or unverified before/after transformation photos.
2. **Creative & Copy Policy Triggers (创意与文案触发机审)**
   - Direct personal-attribute targeting on Meta (`"Do you suffer from..."`, `"Are you struggling with..."`).
   - Absolute / medical claims (`"100% effective"`, `"instant cure"`, `"guaranteed income"`).
   - Unlicensed trademarked logos, celebrity likenesses, or copyrighted audio/IP.
3. **Weak Account Infrastructure & Dirty Network Environment (账户权重低 + 网络环境污染)**
   - Self-serve personal accounts hit tight daily caps and sudden disabled loops.
   - Logging into Business Manager (BM) from shared public VPNs or fluctuating datacenter IPs triggers immediate suspicious-activity locks.

## 2. Pixel + Conversions API (CAPI) Deduplication Checklist

- [ ] Install both Browser Pixel and Server-side CAPI (Meta CAPI / TikTok Events API).
- [ ] Pass identical `event_id` on `ViewContent`, `AddToCart`, `InitiateCheckout`, and `Purchase` to prevent double counting.
- [ ] Verify Event Match Quality (EMQ) ≥ 7.0 by hashing `email`, `phone`, `fbp`/`fbc`, and `client_user_agent`.
- [ ] Verify domain ownership inside Business Manager before scaling spend.

## 3. Official Queue (7–10 Days) vs Fast-Track Managed Agency Onboarding

- Self-applying through official portals frequently takes **7–10 business days** and gets rejected over minor footer/compliance omissions.
- Preparing all 18 checklist items via the **[Online Pre-Audit Tool](https://wanhelove-max.github.io/wanhe-ad-automation-kit/)** before submission cuts rejection rates dramatically.
- Need 1-on-1 fast-track agency onboarding (1–2 business days), managed top-ups, or dedicated compliance evaluation? Visit **[WANHE AI Ad Accounts](https://ai.wanhe.info/ad-accounts/)**.
