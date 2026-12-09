# ATS Jobs Scraper: Greenhouse, Lever, Ashby & Personio Starter Kit

[![Run on Apify](https://apify.com/button/button.svg)](https://apify.com/datapipes/ats-company-jobs-scraper)
[![Actor Status](https://apify.com/actor-badge?actor=datapipes/ats-company-jobs-scraper)](https://apify.com/datapipes/ats-company-jobs-scraper)

Runnable **Python**, **Node.js**, **Apify CLI**, and **GitHub Actions** templates for **[ATS Jobs Scraper: Greenhouse, Lever, Ashby & Personio (`datapipes/ats-company-jobs-scraper`)](https://apify.com/datapipes/ats-company-jobs-scraper)**.

Turn live public career boards into structured B2B outbound buying signals without proxies, logins, or fragile HTML scraping:

- **8 public ATS platforms in one flat schema:** Greenhouse (`pay_transparency`), Ashby (`includeCompensation`), Lever US & Lever EU (`api.eu.lever.co`), Personio XML, BreezyHR, Rippling, Workable, and SmartRecruiters
- **Deterministic JD tech-stack & compliance buying signals:** Populates `techStackTags` (`Snowflake`, `Salesforce`, `HubSpot`, `Kubernetes`, `Databricks`, `TypeScript`) and `complianceTags` (`SOC 2`, `HIPAA`, `ISO 27001`, `GDPR`) with zero LLM token burn; filter directly via `requiredTechTags`
- **Salary & compensation transparency:** Extracts structured `salaryMin`, `salaryMax`, `salaryCurrency`, and `salaryPeriod` whenever published by Greenhouse or Ashby boards
- **Clay 1-row-per-company velocity mode:** Set `outputMode: "company_summary"` to emit one `<4 KB` flat row per company (`hiringVelocityTier`, `newRolesLast7d`, `newRolesLast30d`, `techStackTags`, `complianceTags`) tailored for Clay's 8 KB cell limit
- **Zero proxies, zero PII:** Pure HTTP JSON/XML calls at `256 MB` RAM under `LIMITED_PERMISSIONS`

## 1-Line Apify CLI Run

```bash
apify call datapipes/ats-company-jobs-scraper \
  --memory=256 \
  --max-total-charge-usd=0.25 \
  --input '{"targets":["ashby:linear","greenhouse:stripe","personio:personio","lever-eu:siteimprove","rippling:rippling"],"keywords":["engineer","sales","security"],"outputMode":"jobs","maxJobsPerCompany":15,"maxTotalJobs":50}'
```

## Quickstart: Python (`apify-client`)

```bash
pip install -r python/requirements.txt
export APIFY_TOKEN="your_apify_token"
python python/run.py --dry-run                       # Preview payload locally
python python/run.py --company-summary               # 1-row-per-company Clay velocity rollup
```

## Quickstart: Node.js (`apify-client`)

```bash
cd node && npm install
export APIFY_TOKEN="your_apify_token"
node index.mjs --dry-run                             # Preview payload locally
node index.mjs                                       # Execute live on Apify Cloud
```

## Scheduled GitHub Actions Workflow

See [`.github/workflows/run-datapipes.yml`](.github/workflows/run-datapipes.yml) using `apify/setup-apify-cli-action`. Store `APIFY_TOKEN` in **Settings -> Secrets and variables -> Actions**.

## Honest Cost & Benchmark Table

All-inclusive Pay-Per-Event (PPE) pricing (`$0.002 / job`, or **`$2.00 / 1,000 jobs`**) with platform compute included and zero proxy charges. Filtered-out roles, duplicate job IDs, and 404 boards cost **`$0.00`**.

| Endpoint / Workload | Apify Cloud AWS Pass Rate (Proxy-Free) | Measured Median Latency | All-Inclusive PPE Cost |
|---|---:|---:|---:|
| Personio XML (`*.jobs.personio.de/xml`) | `100.0%` (15/15) | `11.3 ms` | `$0.002 / job` |
| Ashby (`includeCompensation=true`) | `100.0%` (10/10) | `17.2 ms` | `$0.002 / job` |
| BreezyHR (`*.breezy.hr/json`) | `100.0%` (12/12) | `26.1 ms` | `$0.002 / job` |
| Greenhouse (`pay_transparency=true`) | `100.0%` (10/10) | `39.2 ms` | `$0.002 / job` |
| Lever EU (`api.eu.lever.co`) | `100.0%` (15/15) | `477.1 ms` | `$0.002 / job` |
| Rippling ATS (`api.rippling.com`) | `100.0%` (15/15) | `596.5 ms` | `$0.002 / job` |
| Weekly target-account radar (250 matching roles) | `100%` | `<15 s` total | **`$0.50`** |
| Full multi-ATS market pull (1,000 matching roles) | `100%` | `<45 s` total | **`$2.00`** |

> **Honest caveat:** Compensation fields are populated only when the employer publishes salary bands on its public ATS board (e.g., US pay-transparency states or Ashby comp fields). Private or login-gated portals such as LinkedIn Jobs or Workday CAPTCHA portals are intentionally out of scope.

## Sample Output

See [`sample-output/sample.json`](sample-output/sample.json) and [`sample-output/sample.csv`](sample-output/sample.csv):

```csv
companySlug,atsPlatform,title,hiringCategory,seniority,salaryMin,salaryMax,salaryCurrency,techStackTags,complianceTags,isRemote
linear,ashby,Senior / Staff Fullstack Engineer,engineering,staff_principal,220000,260000,USD,TypeScript|GraphQL,SOC 2,true
stripe,greenhouse,Enterprise Account Executive,sales_gtm,mid,165000,225000,USD,Salesforce|Snowflake,,false
personio,personio,Senior Security Engineer,security_infra,senior,,,,Kubernetes,ISO 27001|SOC 2,false
```

## Use With Apify MCP (Claude / Cursor / VS Code)

```json
{
  "mcpServers": {
    "apify-datapipes-ats-jobs": {
      "url": "https://mcp.apify.com?tools=datapipes/ats-company-jobs-scraper"
    }
  }
}
```

## Related Commercial DataPipes Actors

- [Domain Tech Stack, DNS & DMARC Checker (B2B Email) (`datapipes/b2b-domain-dns-saas-intel`)](https://apify.com/datapipes/b2b-domain-dns-saas-intel) — `$1.25 / 1,000 domains`
- [Polymarket & Kalshi Scraper — Live Odds & Markets API (`datapipes/polymarket-kalshi-odds-scraper`)](https://apify.com/datapipes/polymarket-kalshi-odds-scraper) — `$1.50 / 1,000 markets`
- [PDF Text Extractor (PDF, Word & Excel to Markdown) (`datapipes/pdf-word-excel-text-extractor`)](https://apify.com/datapipes/pdf-word-excel-text-extractor) — `$1.50 / 1,000 docs`
- [Welcome to the Jungle & Arbeitsagentur Jobs Scraper (`datapipes/welcome-to-the-jungle-arbeitsagentur-jobs`)](https://apify.com/datapipes/welcome-to-the-jungle-arbeitsagentur-jobs) — `$1.50 / 1,000 jobs`
