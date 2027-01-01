# JazzHR API: 5 endpoints with pricing and code examples

Call 5 JazzHR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`applytojob/discover-employers`](../models/applytojob/discover-employers.md) | When you do not know an employer's subdomain, or want employers hiring for a title across the whole platform. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=applytojob%2Fdiscover-employers#inspect) |
| [`applytojob/get-application-questions`](../models/applytojob/get-application-questions.md) | The cheapest way to learn what an application requires beyond the standard contact and resume fields; ids match the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=applytojob%2Fget-application-questions#inspect) |
| [`applytojob/get-job`](../models/applytojob/get-job.md) | When you have a job_id from list_jobs or search_jobs, or a pasted https://<employer>.applytojob.com/apply/<job_id>/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=applytojob%2Fget-job#inspect) |
| [`applytojob/list-jobs`](../models/applytojob/list-jobs.md) | Start here with an employer subdomain (the <employer> in <employer>.applytojob.com) or a pasted board URL to enumerate openings with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=applytojob%2Flist-jobs#inspect) |
| [`applytojob/search-jobs`](../models/applytojob/search-jobs.md) | When you need JazzHR's own keyword match or a filter by state, city or employment type instead of a substring over titles. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=applytojob%2Fsearch-jobs#inspect) |

## Quick start

[Preview `applytojob/discover-employers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=applytojob%2Fdiscover-employers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "applytojob/discover-employers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
