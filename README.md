# ServerCostIndex — Open 24-Month VPS TCO, Port 25 SMTP & Server Comparison Methodology

[![Methodology](https://img.shields.io/badge/Methodology-Open%20E--E--A--T-0f766e)](https://servercostindex.online/en/methodology/)
[![Zero Affiliate Markup](https://img.shields.io/badge/Rankings-Zero%20Affiliate%20Markup-1d4ed8)](https://servercostindex.online/en/about/)
[![Proof Sample](https://img.shields.io/badge/Verification-5--Claim%20Proof%20JSON-334155)](https://servercostindex.online/api/public/sample-claims.json)

Independent, transparent mathematical formulas and evidence-classification standards powering **[ServerCostIndex.online](https://servercostindex.online/en/)** — an infrastructure intelligence platform for **VPS price comparison**, **24-month Total Cost of Ownership (TCO)**, **renewal price trap detection**, **outbound Port 25 SMTP policies**, **dedicated server comparison**, and **extra IPv4 pricing**.

> **Dataset Protection Notice:** This repository publishes **open formulas, verification standards, and methodology only** — zero proprietary server pricing datasets are distributed here. A bounded 5-record verification proof sample is available at [sample-claims.json](https://servercostindex.online/api/public/sample-claims.json).

---

## Live Research Hubs & Comparison Tools

| Intelligence Hub / Tool | What It Solves | Direct Link |
|---|---|---|
| **Server Intelligence Index** | Cross-provider 24m USD TCO win-rate leaderboard & 1 GB–64 GB RAM benchmark curve | [servercostindex.online/en/server-intelligence/](https://servercostindex.online/en/server-intelligence/) |
| **Dedicated Server Comparison** | Bare-metal 24m TCO, setup fees, `/29` IPv4 cost & Windows Server SPLA licensing | [servercostindex.online/en/dedicated/comparison/](https://servercostindex.online/en/dedicated/comparison/) |
| **VPS Hosting & Renewal Explorer** | Compare VPS providers by 24m TCO, renewal jump %, NVMe, and Port 25 policy | [servercostindex.online/en/vps/](https://servercostindex.online/en/vps/) |
| **Provider Real-TCO Audits** | Deep-dive pricing audits (`digitalocean vps pricing`, `vultr pricing`, `ovh vps pricing`, `hetzner`, `linode`) | [servercostindex.online/en/providers/digitalocean/](https://servercostindex.online/en/providers/digitalocean/) |
| **Hosting Claim Gap Index** | Advertised marketing claims vs. verified official documentation | [servercostindex.online/en/tools/claim-gap-index/](https://servercostindex.online/en/tools/claim-gap-index/) |
| **Conflicting Claims Tracker** | Sourced arbiter log of contradicted Port 25, pricing, and checkout claims | [servercostindex.online/en/tools/conflicting-claims/](https://servercostindex.online/en/tools/conflicting-claims/) |
| **Port 25 Unblock Timeline Planner** | Realistic Day-1 SMTP readiness (account age, paid invoice, KYC, extra IPv4) | [servercostindex.online/en/tools/port-25-timeline-planner/](https://servercostindex.online/en/tools/port-25-timeline-planner/) |

---

## 1. 24-Month Total Cost of Ownership (TCO) Formula

Introductory promo stickers frequently hide steep Year-2 renewal increases. ServerCostIndex normalizes every plan to **24-month USD TCO** using dated FX rates:

- **Monthly billing:** `TCO_24m = setup_fee + (promo_months * entry_price) + ((24 - promo_months) * renewal_price)`
- **Annual billing:** `TCO_24m = setup_fee + entry_price + renewal_price`
- **Reference Implementation:** [`tco_formula.py`](./tco_formula.py)

## 2. Graded 4-Tier Evidence Classifications

Every claim published on [ServerCostIndex](https://servercostindex.online/en/methodology/) carries one of four graded classifications:

1. **Officially Documented** — Explicitly stated on the provider's official pricing or documentation URL.
2. **Independently Tested** — Confirmed via reproducible operational checks.
3. **Calculated** — Derived deterministically from documented inputs (24m TCO, renewal jump %, FX-normalized USD).
4. **Unverified** — Missing primary-source documentation; excluded from positive recommendations and Port 25 denominators.

## 3. Editorial Ownership & Corrections
- **Operator:** Salah Eddine (ServerCostIndex Infrastructure & Deliverability Research) — [About & Corrections](https://servercostindex.online/en/about/)
- **Methodology & Public Changelog:** [servercostindex.online/en/methodology/](https://servercostindex.online/en/methodology/)
- **Corrections Contact:** `corrections@servercostindex.online`
