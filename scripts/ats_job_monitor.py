import json
import os
import sys
import httpx

ACTOR_URL = "https://api.apify.com/v2/acts/reborn_evo~ats-jobs-scraper/run-sync-get-dataset-items"


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        sys.exit(1)

    payload = {
        "boards": ["ashby:linear", "greenhouse:stripe"],
        "keywordFilter": "engineer",
        "remoteOnly": False,
        "maxJobsPerBoard": 20,
    }
    resp = httpx.post(ACTOR_URL, params={"token": token}, json=payload, timeout=120.0)
    resp.raise_for_status()
    jobs = resp.json()

    with open("jobs_output.json", "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2)
    print(f"Fetched {len(jobs)} matching jobs -> jobs_output.json")


if __name__ == "__main__":
    main()
