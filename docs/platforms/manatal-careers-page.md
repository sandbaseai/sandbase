# Manatal Careers Page API: 3 endpoints with pricing and code examples

Call 3 Manatal Careers Page endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`careers-page/get-company`](../models/careers-page/get-company.md) | Looking up company overview, website, logo, and social links for a Manatal-hosted career page. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=careers-page%2Fget-company#inspect) |
| [`careers-page/get-job`](../models/careers-page/get-job.md) | Reading the full description, location, department, and apply link of a specific careers-page.com job posting. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=careers-page%2Fget-job#inspect) |
| [`careers-page/list-jobs`](../models/careers-page/list-jobs.md) | Listing or searching open roles on a company's careers-page.com board with pagination. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=careers-page%2Flist-jobs#inspect) |

## Quick start

[Preview `careers-page/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=careers-page%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "careers-page/get-company", "slug": "manatal"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
