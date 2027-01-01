# SEEK API: 5 endpoints with pricing and code examples

Call 5 SEEK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`seek/company`](../models/seek/company.md) | Look up an employer profile on SEEK using a company identifier or page URL to retrieve company size, industry, review ratings, and… | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=seek%2Fcompany#inspect) |
| [`seek/company-jobs`](../models/seek/company-jobs.md) | List active job openings for a specific employer on SEEK using their numeric advertiser ID. Retrieve position details, compensation… | [$0.00575 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=seek%2Fcompany-jobs#inspect) |
| [`seek/company-reviews`](../models/seek/company-reviews.md) | List employee reviews, overall ratings, pros, and cons for an employer using its SEEK profile identifier or company URL. | [$0.013437 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=seek%2Fcompany-reviews#inspect) |
| [`seek/job-detail`](../models/seek/job-detail.md) | Look up detailed information for a single job posting on SEEK, Jobstreet, or JobsDB using its URL or job ID. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=seek%2Fjob-detail#inspect) |
| [`seek/search`](../models/seek/search.md) | Search job listings across supported SEEK regional markets using keywords and location filters. Returns posting details, compensation… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=seek%2Fsearch#inspect) |

## Quick start

[Preview `seek/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=seek%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seek/company", "company_id": "432303"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
