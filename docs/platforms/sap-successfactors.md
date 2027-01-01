# SAP SuccessFactors API: 2 endpoints with pricing and code examples

Call 2 SAP SuccessFactors endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`successfactors/get-job`](../models/successfactors/get-job.md) | With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs job_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=successfactors%2Fget-job#inspect) |
| [`successfactors/search-jobs`](../models/successfactors/search-jobs.md) | Start here with any career-site URL running on SAP SuccessFactors / jobs2web (rmkcdn.successfactors.com assets, /job/{slug}/{id}/ posting… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=successfactors%2Fsearch-jobs#inspect) |

## Quick start

[Preview `successfactors/get-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=successfactors%2Fget-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "successfactors/get-job", "url": "https://jobs.fraunhofer.de/job/Chemnitz-Initiativbewerbung-administrative-Fachkr%C3%A4fte-09126/765197101/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
