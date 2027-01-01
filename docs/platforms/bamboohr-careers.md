# BambooHR Careers API: 2 endpoints with pricing and code examples

Call 2 BambooHR Careers endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bamboohr/get-job`](../models/bamboohr/get-job.md) | Reading the full description, location, experience, and status of a specific job ID from list_jobs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bamboohr%2Fget-job#inspect) |
| [`bamboohr/list-jobs`](../models/bamboohr/list-jobs.md) | Listing or searching open jobs on a company's <company>.bamboohr.com/careers board. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bamboohr%2Flist-jobs#inspect) |

## Quick start

[Preview `bamboohr/get-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bamboohr%2Fget-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bamboohr/get-job", "company": "armstrongfluidtechnology", "job_id": "452"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
