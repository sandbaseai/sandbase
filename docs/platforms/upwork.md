# Upwork API: 3 endpoints with pricing and code examples

Call 3 Upwork endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`upwork/freelancers`](../models/upwork/freelancers.md) | Search Upwork freelancer profiles by keyword, continent, and rating status. Returns profile summaries, hourly rates, skills, earnings, and… | [$0.002084–$0.04168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=upwork%2Ffreelancers#inspect) |
| [`upwork/job-detail`](../models/upwork/job-detail.md) | Get detailed information about a single public Upwork job posting using its URL or job ID. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=upwork%2Fjob-detail#inspect) |
| [`upwork/jobs`](../models/upwork/jobs.md) | Search Upwork job postings by keyword, with up to 25 fresh listings per request. | [variable (reference: $0.007)](https://sandbaseai.github.io/cli/?model=upwork%2Fjobs#inspect) |

## Quick start

[Preview `upwork/freelancers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=upwork%2Ffreelancers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upwork/freelancers", "keyword": "web scraping"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
