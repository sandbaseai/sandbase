# Gupy API: 4 endpoints with pricing and code examples

Call 4 Gupy endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gupy/company`](../models/gupy/company.md) | To confirm a Gupy employer subdomain exists and inspect its branding, description, total open jobs, and hiring footprint before listing… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gupy%2Fcompany#inspect) |
| [`gupy/company-jobs`](../models/gupy/company-jobs.md) | To enumerate open positions at a known Gupy employer subdomain, optionally filtered by keyword, workplace mode, city, state (name or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gupy%2Fcompany-jobs#inspect) |
| [`gupy/job`](../models/gupy/job.md) | To read the complete job description, requirements, hiring stages, and deadlines for a specific Gupy posting obtained from search_jobs or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gupy%2Fjob#inspect) |
| [`gupy/search-jobs`](../models/gupy/search-jobs.md) | To discover open jobs across Gupy Brazil by keyword, workplace mode (remote, hybrid, on-site), or Brazilian state, and obtain employer… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gupy%2Fsearch-jobs#inspect) |

## Quick start

[Preview `gupy/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gupy%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gupy/company", "company": "qualitydigital"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
