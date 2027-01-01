# Comeet API: 3 endpoints with pricing and code examples

Call 3 Comeet endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`comeet/company`](../models/comeet/company.md) | To confirm a Comeet board exists and inspect company metadata, open role count, and department/location facets before listing jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comeet%2Fcompany#inspect) |
| [`comeet/job`](../models/comeet/job.md) | To read the complete description, requirements, and structured metadata of one Comeet job posting by company + company_uid + position_uid… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comeet%2Fjob#inspect) |
| [`comeet/jobs`](../models/comeet/jobs.md) | To browse or search open jobs on a Comeet career board by keyword, department, location, country, remote status, or employment type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comeet%2Fjobs#inspect) |

## Quick start

[Preview `comeet/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=comeet%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "comeet/company", "company": "xsightlabs", "company_uid": "46.00C"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
