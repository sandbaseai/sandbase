# Amazon Jobs API: 2 endpoints with pricing and code examples

Call 2 Amazon Jobs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amazon-jobs/get-job`](../models/amazon-jobs/get-job.md) | Reading the full description and qualifications of a specific Amazon Jobs posting ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=amazon-jobs%2Fget-job#inspect) |
| [`amazon-jobs/search-jobs`](../models/amazon-jobs/search-jobs.md) | Finding open roles at Amazon or AWS by keyword, country, city, or job category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=amazon-jobs%2Fsearch-jobs#inspect) |

## Quick start

[Preview `amazon-jobs/get-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amazon-jobs%2Fget-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-jobs/get-job", "job_id": "10526510"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
