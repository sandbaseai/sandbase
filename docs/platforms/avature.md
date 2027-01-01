# Avature API: 3 endpoints with pricing and code examples

Call 3 Avature endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`avature/job`](../models/avature/job.md) | Use this after jobs (or with a pasted Avature job URL) to read the complete job description, qualifications, structured metadata fields… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=avature%2Fjob#inspect) |
| [`avature/jobs`](../models/avature/jobs.md) | Use this to enumerate or keyword-search open roles on an Avature portal. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=avature%2Fjobs#inspect) |
| [`avature/portal`](../models/avature/portal.md) | Start here to confirm a tenant subdomain and portal path exist on Avature, inspect total open roles and available search facets, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=avature%2Fportal#inspect) |

## Quick start

[Preview `avature/job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=avature%2Fjob) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "avature/job", "job_id": "32654", "tenant": "uclahealth"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
