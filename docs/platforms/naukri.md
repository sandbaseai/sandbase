# Naukri API: 2 endpoints with pricing and code examples

Call 2 Naukri endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`naukri/company-jobs`](../models/naukri/company-jobs.md) | List active job listings from a specific employer profile on Naukri or Naukrigulf using the company URL. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=naukri%2Fcompany-jobs#inspect) |
| [`naukri/search`](../models/naukri/search.md) | Search job listings on Naukri using keywords. Returns matching job postings with company names, locations, experience requirements,… | [$0.002084–$0.008336 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=naukri%2Fsearch#inspect) |

## Quick start

[Preview `naukri/company-jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=naukri%2Fcompany-jobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naukri/company-jobs", "url": "https://www.naukri.com/cognizant-overview-4156?tab=jobs"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
