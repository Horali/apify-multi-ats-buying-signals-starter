"""Runnable Python starter for datapipes/ats-company-jobs-scraper."""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

ACTOR_ID = "datapipes/ats-company-jobs-scraper"

DEFAULT_INPUT: dict[str, Any] = {
    "targets": [
        "ashby:linear",
        "greenhouse:stripe",
        "personio:personio",
        "lever-eu:siteimprove",
        "rippling:rippling",
    ],
    "keywords": ["engineer", "sales", "security"],
    "requiredTechTags": [],
    "remoteOnly": False,
    "postedWithinDays": 30,
    "outputMode": "jobs",
    "maxJobsPerCompany": 15,
    "maxTotalJobs": 50,
}


def build_input(
    *,
    targets: list[str] | None = None,
    keywords: list[str] | None = None,
    company_summary: bool = False,
    max_total_jobs: int = 50,
) -> dict[str, Any]:
    """Build deterministic input payload matching AtsJobsInput."""
    payload = dict(DEFAULT_INPUT)
    if targets:
        payload["targets"] = targets
    if keywords:
        payload["keywords"] = keywords
    payload["outputMode"] = "company_summary" if company_summary else "jobs"
    payload["maxTotalJobs"] = max_total_jobs
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run datapipes/ats-company-jobs-scraper via apify-client."
    )
    parser.add_argument("--dry-run", action="store_true", help="Print payload without calling Apify.")
    parser.add_argument("--target", action="append", default=[], help="ATS target like ashby:linear (repeatable).")
    parser.add_argument("--keyword", action="append", default=[], help="Title/department keyword filter (repeatable).")
    parser.add_argument(
        "--company-summary",
        action="store_true",
        help="Emit 1-row-per-company Clay hiring-velocity summary (outputMode=company_summary).",
    )
    parser.add_argument("--max-total-jobs", type=int, default=50, help="Maximum total jobs emitted.")
    parser.add_argument("--max-usd", type=float, default=0.50, help="Hard maxTotalChargeUsd spending cap.")
    args = parser.parse_args()

    run_input = build_input(
        targets=args.target or None,
        keywords=args.keyword or None,
        company_summary=args.company_summary,
        max_total_jobs=args.max_total_jobs,
    )
    if args.dry_run:
        print(
            json.dumps(
                {
                    "actor": ACTOR_ID,
                    "memoryMbytes": 256,
                    "maxTotalChargeUsd": args.max_usd,
                    "pricingUsdPer1k": 2.00,
                    "input": run_input,
                },
                indent=2,
            )
        )
        return 0

    token = os.getenv("APIFY_TOKEN")
    if not token:
        print("ERROR: Set APIFY_TOKEN in your environment first.", file=sys.stderr)
        return 1

    from apify_client import ApifyClient  # noqa: PLC0415

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(
        run_input=run_input,
        memory_mbytes=256,
        max_total_charge_usd=args.max_usd,
    )
    rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    with_signals = [r for r in rows if r.get("techStackTags") or r.get("complianceTags")]
    print(f"Extracted {len(rows)} ATS rows ({len(with_signals)} with JD tech/compliance signals).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
