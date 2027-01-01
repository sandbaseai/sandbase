# StepStone API: 4 endpoints with pricing and code examples

Call 4 StepStone endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stepstone/company`](../models/stepstone/company.md) | Fetch company profile details from StepStone using a company page URL, slug, or company identifier. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=stepstone%2Fcompany#inspect) |
| [`stepstone/company-jobs`](../models/stepstone/company-jobs.md) | List active job postings for a specific company on StepStone using a company URL, slug, or ID. Returns up to 25 job listings per page with… | [$0.0075 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=stepstone%2Fcompany-jobs#inspect) |
| [`stepstone/job-detail`](../models/stepstone/job-detail.md) | Look up full job posting details from StepStone Germany or Austria using a job ID or URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=stepstone%2Fjob-detail#inspect) |
| [`stepstone/search`](../models/stepstone/search.md) | Search job listings on StepStone by job title or skill keyword and optional location. Returns matching postings with company names,… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=stepstone%2Fsearch#inspect) |

## Quick start

[Preview `stepstone/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stepstone%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepstone/company", "company": "https://www.stepstone.de/cmp/de/lekker-Energie-GmbH-19266/jobs.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
