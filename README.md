# B2B Lead Enrichment, ATS Jobs & LLM Pricing Automation Starters

Ready-to-use **n8n workflows** and **Python starter scripts** for B2B lead generation, automated recruiting alerts, and LLM cost optimization — powered by proxy-free Apify Actors (runs on Apify's free `$5/month` credit with **$0 upfront**).

## Included Starters

| Starter | Use Case | Powered By |
|---|---|---|
| `workflows/n8n-lead-enrichment.json` & `scripts/enrich_leads.py` | Enrich domains with emails, socials, tech stack, pricing & hiring signals | [Company Lead & Signal Enricher](https://apify.com/reborn_evo/company-lead-signal-enricher) |
| `workflows/n8n-ats-job-alerts.json` & `scripts/ats_job_monitor.py` | Monitor Greenhouse, Lever & Ashby boards for new roles | [ATS Jobs Scraper](https://apify.com/reborn_evo/ats-jobs-scraper) |
| `scripts/pick_cheapest_llm.py` | Query live LLM $/1M token pricing & pick cheapest tool-calling models | [LLM Pricing & Model Specs Tracker](https://apify.com/reborn_evo/llm-pricing-models-tracker) |

## Quick Setup (Python)

1. Get a free API token at [Apify Console](https://console.apify.com/account/integrations) (`$5/mo` free usage included).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your token and run any script:
   ```bash
   export APIFY_TOKEN="your_token_here"
   python scripts/enrich_leads.py
   python scripts/ats_job_monitor.py
   python scripts/pick_cheapest_llm.py
   ```

## Quick Setup (n8n)

1. Open n8n and import either `workflows/n8n-ats-job-alerts.json` or `workflows/n8n-lead-enrichment.json`.
2. Replace `YOUR_APIFY_TOKEN` in the HTTP Request node query parameter (`token`).
3. Activate the workflow.

## License
MIT
