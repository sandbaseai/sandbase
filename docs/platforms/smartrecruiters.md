# SmartRecruiters API: 4 endpoints with pricing and code examples

Call 4 SmartRecruiters endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`smartrecruiters/find-companies`](../models/smartrecruiters/find-companies.md) | When you know an employer's name but not its SmartRecruiters identifier. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=smartrecruiters%2Ffind-companies#inspect) |
| [`smartrecruiters/get-job`](../models/smartrecruiters/get-job.md) | For a pasted posting URL in any SmartRecruiters shape (jobs.smartrecruiters.com/<company>/<id>-<slug>, /ni/<company>/<uuid>,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=smartrecruiters%2Fget-job#inspect) |
| [`smartrecruiters/list-company-jobs`](../models/smartrecruiters/list-company-jobs.md) | List job postings for an employer using a company name or career URL. Filter listings by location or department keywords to gather current… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=smartrecruiters%2Flist-company-jobs#inspect) |
| [`smartrecruiters/search-jobs`](../models/smartrecruiters/search-jobs.md) | Start here for a keyword or cross-company search, or for a company's newest openings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=smartrecruiters%2Fsearch-jobs#inspect) |

## Quick start

[Preview `smartrecruiters/find-companies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=smartrecruiters%2Ffind-companies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/find-companies", "query": "bosch"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
