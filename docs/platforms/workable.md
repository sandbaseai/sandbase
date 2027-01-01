# Workable API: 6 endpoints with pricing and code examples

Call 6 Workable endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`workable/board-job`](../models/workable/board-job.md) | Full text of a posting found with search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=workable%2Fboard-job#inspect) |
| [`workable/company-jobs`](../models/workable/company-jobs.md) | List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=workable%2Fcompany-jobs#inspect) |
| [`workable/employer`](../models/workable/employer.md) | Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=workable%2Femployer#inspect) |
| [`workable/employer-job`](../models/workable/employer-job.md) | Full text, application link and application questions for a job listed by employer_jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=workable%2Femployer-job#inspect) |
| [`workable/employer-jobs`](../models/workable/employer-jobs.md) | List an employer's open roles when you know its Workable account slug or careers URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=workable%2Femployer-jobs#inspect) |
| [`workable/search`](../models/workable/search.md) | Discovery across employers. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=workable%2Fsearch#inspect) |

## Quick start

[Preview `workable/board-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=workable%2Fboard-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/board-job", "id": "7ebead69-4c03-4994-9946-e8d193dda267"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
