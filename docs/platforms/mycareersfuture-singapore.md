# MyCareersFuture Singapore API: 3 endpoints with pricing and code examples

Call 3 MyCareersFuture Singapore endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mycareersfuture-gov-sg/get-company`](../models/mycareersfuture-gov-sg/get-company.md) | Retrieving an employer's official name, SSIC 2020 industry classification, company description, and logo by Singapore UEN. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=mycareersfuture-gov-sg%2Fget-company#inspect) |
| [`mycareersfuture-gov-sg/get-job`](../models/mycareersfuture-gov-sg/get-job.md) | Fetching the full job description, required skills, minimum years of experience, vacancies, salary, and employer details for a specific… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mycareersfuture-gov-sg%2Fget-job#inspect) |
| [`mycareersfuture-gov-sg/search-jobs`](../models/mycareersfuture-gov-sg/search-jobs.md) | Finding open jobs in Singapore with salary ranges, company UEN, employment types, position levels, districts, and application counts. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mycareersfuture-gov-sg%2Fsearch-jobs#inspect) |

## Quick start

[Preview `mycareersfuture-gov-sg/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mycareersfuture-gov-sg%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mycareersfuture-gov-sg/get-company", "uen": "196800306E"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
