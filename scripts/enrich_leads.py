import csv
import os
import sys
import httpx

ACTOR_URL = "https://api.apify.com/v2/acts/reborn_evo~company-lead-signal-enricher/run-sync-get-dataset-items"


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        sys.exit(1)

    domains = sys.argv[1:] or ["apify.com", "linear.app"]
    payload = {
        "domains": domains,
        "includeHiringSignals": True,
        "includeTechStack": True,
        "followContactPages": True,
        "maxConcurrency": 5,
    }
    resp = httpx.post(ACTOR_URL, params={"token": token}, json=payload, timeout=120.0)
    resp.raise_for_status()
    rows = resp.json()

    with open("enriched_leads.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["domain", "emails", "techStack", "hasPricingPage", "isHiring", "atsProviders"],
        )
        writer.writeheader()
        for r in rows:
            writer.writerow(
                {
                    "domain": r.get("domain", ""),
                    "emails": ";".join(r.get("emails") or []),
                    "techStack": ";".join(r.get("techStack") or []),
                    "hasPricingPage": r.get("hasPricingPage", False),
                    "isHiring": r.get("isHiring", False),
                    "atsProviders": ";".join(r.get("atsProviders") or []),
                }
            )
    print(f"Saved {len(rows)} enriched leads to enriched_leads.csv")


if __name__ == "__main__":
    main()
