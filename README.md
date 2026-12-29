# Verified Solo-Buildable Paid Micro-SaaS & Extensions Dataset (2026)

A curated, audited dataset of **real paying micro-SaaS tools, static web utilities, and browser extensions** that a solo developer can realistically build and monetize — filtered from 31,600+ commercial domains with mega-corporations removed.

- **Free 30-product sample:** [Download CSV or JSON](https://github.com/WooodHead/verified-paid-micro-saas-2026/releases/tag/sample-v1.2).
- **Live App Store & Extension Opportunities (200 OK)**: [https://windseed.app/app-niches-database?utm_source=github&utm_medium=readme&utm_campaign=vpms_2026](https://windseed.app/app-niches-database?utm_source=github&utm_medium=readme&utm_campaign=vpms_2026)
- **Live SaaS Pricing & Audit Desk (TeardownDesk)**: [https://audit.windtask.com/?utm_source=github&utm_medium=readme&utm_campaign=vpms_2026](https://audit.windtask.com/?utm_source=github&utm_medium=readme&utm_campaign=vpms_2026)
- **License**: MIT (sample data + analysis scripts)
- **Last Verified**: 2026-12-20

## Why This Dataset Exists

Most "SaaS ideas" lists on the internet recycle unvalidated guesses or billion-dollar companies. Every entry in this benchmark was verified against live public pricing pages, deduplicated by root domain, filtered to solo-achievable technical architectures (`Extension / Plugin` and `Static Frontend`), and enriched with Open PageRank (OPR) and Tranco traffic signals.

## 2026 Benchmark Summary (Full 500-Product Audit)

| Segment | Count | Share |
| :--- | ---: | ---: |
| Browser Extensions & Platform Plugins | 256 | 51.2% |
| Static Frontend & Local Web Tools | 244 | 48.8% |
| Monthly / Subscription Billing | 367 | 73.4% |
| One-Time Payment Products | 95 | 19.0% |
| Annual-Only Products | 38 | 7.6% |

[Order a current-price check for up to ten SaaS competitors ($36.25)](https://promotedby.ai/marketplace/verify-pricing-for-ten-saas-competitors-with-sou-y9j3). The CSV includes prices, billing terms, official sources, and the date checked. [See a three-row pricing check](pricing-check-example.csv). PromotedBy takes Base USDC for this service. [Order on WURK ($32.22)](https://wurk.fun/store/fa3e30dd-a092-4262-aedb-5e24a50683e0) for delivery within one day after funding and receipt of the URLs.

### What will a client form without vendor branding cost at 5,000 responses a month?

The [free sample and scope](https://windseed-pricing-access.stairbook.workers.dev/) show why multiplying the displayed monthly price by twelve can miss the actual annual bill. The full report compares ten paid plans from Tally, Fillout, HeyForm, Typeform and Youform at 1,000, 5,000 and 10,000 responses per month. It includes official price links and separates published totals from calculations.

The [20 December 2026 JSON edition](https://windseed-pricing-access.stairbook.workers.dev/v1/form-builder-prices) costs **0.05 USDC on Base** per download. A normal GET returns a free HTTP 402 quote. An x402 client can accept the quote to buy the file. Each paid call returns the same report.

## Free Sample: Top 15 Verified Products (30 Full Rows in CSV/JSON)

| # | Product | Starting Price | Billing | Build Type | OPR | Pricing Evidence |
| ---: | :--- | :--- | :--- | :--- | ---: | :--- |
| 1 | [Bizprofile](https://www.bizprofile.net/) | `$15/mo` | Monthly / Yearly | Static Frontend | 4.07 | [Pricing](https://www.bizprofile.net/pricing) |
| 2 | [Aqurate.ai](https://aqurate.ai/) | `€49/mo` | Monthly | Extension / Plugin | 3.59 | [Pricing](https://aqurate.ai/) |
| 3 | [ExRx.net](https://exrx.net/) | `$7.00/yr` | Yearly | Static Frontend | 5.6 | [Pricing](https://exrx.net/Premium) |
| 4 | [HyperSKU](https://www.hypersku.com/) | `$10/mo` | Monthly | Extension / Plugin | 4.08 | [Pricing](https://www.hypersku.com/pricing/) |
| 5 | [awork](https://www.awork.com/) | `£5/mo` | Monthly / Yearly | Static Frontend | 4.94 | [Pricing](https://www.awork.com/pricing) |
| 6 | [Speechma](https://speechma.com/) | `$9/mo` | Monthly | Extension / Plugin | 2.66 | [API pricing](https://speechma.com/api/#pricing) |
| 7 | [Scenario](https://www.scenario.com/features/pixelate/) | `$15/mo` | Monthly / Yearly | Static Frontend | 5.71 | [Pricing](https://www.scenario.com/pricing) |
| 8 | [2FAS Pass](https://2fas.com/) | `$9.99/yr` | Yearly | Extension / Plugin | 5.79 | [Pricing](https://2fas.com/pass/pricing/) |
| 9 | [Writing An Interpreter In Go](https://interpreterbook.com/) | `$29` | One-time | Static Frontend | 5.14 | [Pricing](https://interpreterbook.com/#buy) |
| 10 | [Sup Dropshipping - Supdropshipping](https://www.supdropshipping.com/) | `$19.9/mo` | Monthly | Extension / Plugin | 4.72 | [Pricing](https://www.supdropshipping.com/pricing/) |
| 11 | [Leelo](https://leelo-ai.com/) | `$9` | One-time | Extension / Plugin | 4.52 | [Pricing](https://leelo-ai.com/) |
| 12 | [Startup Stash](https://startupstash.com/) | `$99` | One-time | Static Frontend | 5.98 | [Pricing](https://startupstash.com/get-listed/) |
| 13 | [Fabric](https://fabric.so/) | `$8/mo` | Monthly / Yearly | Extension / Plugin | 4.21 | [Pricing](https://fabric.so/pricing-and-plans-for-teams) |
| 14 | [AskYourPDF](https://askyourpdf.com/) | `$11.99/mo` | Monthly / Yearly | Extension / Plugin | 5.44 | [Pricing](https://askyourpdf.com/pricing) |
| 15 | [FoundrList](https://foundrlist.com/) | `$10` | One-time | Static Frontend | 5.95 | [Pricing](https://foundrlist.com/) |

## Files Included

- `sample-30-verified-paid-micro-saas.csv` — 30 verified solo-buildable paid products (CSV)
- `sample-30-verified-paid-micro-saas.json` — Same 30 verified records in structured JSON
- `analyze.py` — Zero-dependency Python CLI to summarize pricing models, categories, and difficulty scores

## Quick Start

```bash
python3 analyze.py
```

## Full 500-Product Dataset (CSV + JSON)

Browse live pricing benchmarks and automated SaaS audit tools at:

**[https://audit.windtask.com/?utm_source=github&utm_medium=readme&utm_campaign=vpms_2026](https://audit.windtask.com/?utm_source=github&utm_medium=readme&utm_campaign=vpms_2026)**

## Companion Open Dataset

- **[Paid Chrome Extensions & US Paid iOS Apps Opportunity Dataset (2026)](https://github.com/WooodHead/paid-chrome-extensions-ios-apps-2026)** — 30-row MIT open sample + Python analyzer highlighting high-demand paid extensions & iOS apps rated below 4.2★ ([Full 300-row database](https://windseed.app/app-niches-database)).

## Tested Tooling & Cost Guides

- [Firecrawl vs DIY Playwright Web Scrapers (2026 Cost Breakdown)](https://windseed.app/blog/firecrawl-vs-diy-web-scrapers-ai-agents-2026) — verified 2026 credit pricing, 10,000-page worked cost comparison, and companion AI workflow stack *(disclosure: includes partner links)*.
