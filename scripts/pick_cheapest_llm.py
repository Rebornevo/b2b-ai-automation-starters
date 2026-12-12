import os
import sys
import httpx

ACTOR_URL = "https://api.apify.com/v2/acts/reborn_evo~llm-pricing-models-tracker/run-sync-get-dataset-items"


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN environment variable first.", file=sys.stderr)
        sys.exit(1)

    payload = {
        "providers": ["openai", "anthropic", "google", "deepseek"],
        "minContextLength": 128000,
        "requireTools": True,
        "sortBy": "cheapest",
        "maxModels": 10,
    }
    resp = httpx.post(ACTOR_URL, params={"token": token}, json=payload, timeout=120.0)
    resp.raise_for_status()
    models = resp.json()

    for m in models:
        print(
            f"{m['id']:40s} | ctx={m['contextLength']:7d} | "
            f"in=${m['promptPricePer1MUsd']} | out=${m['completionPricePer1MUsd']}"
        )


if __name__ == "__main__":
    main()
