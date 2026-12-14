# SmartRecruiters API: 4 endpoints with pricing and code examples

Call 4 SmartRecruiters endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`smartrecruiters/find-companies`](../models/smartrecruiters/find-companies.md) | When you know an employer's name but not its SmartRecruiters identifier. | about $0.01 per call |
| [`smartrecruiters/get-job`](../models/smartrecruiters/get-job.md) | For a pasted posting URL in any SmartRecruiters shape (jobs.smartrecruiters.com/<company>/<id>-<slug>, /ni/<company>/<uuid>,… | about $0.01 per call |
| [`smartrecruiters/list-company-jobs`](../models/smartrecruiters/list-company-jobs.md) | To enumerate a company's openings, e.g. | about $0.01 per call |
| [`smartrecruiters/search-jobs`](../models/smartrecruiters/search-jobs.md) | Start here for a keyword or cross-company search, or for a company's newest openings. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/find-companies", "query": "bosch"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
