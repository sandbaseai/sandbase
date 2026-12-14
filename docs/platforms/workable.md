# Workable API: 6 endpoints with pricing and code examples

Call 6 Workable endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`workable/board-job`](../models/workable/board-job.md) | Full text of a posting found with search. | about $0.01 per call |
| [`workable/company-jobs`](../models/workable/company-jobs.md) | List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL. | about $0.01 per call |
| [`workable/employer`](../models/workable/employer.md) | Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on. | about $0.01 per call |
| [`workable/employer-job`](../models/workable/employer-job.md) | Full text, application link and application questions for a job listed by employer_jobs. | about $0.01 per call |
| [`workable/employer-jobs`](../models/workable/employer-jobs.md) | List an employer's open roles when you know its Workable account slug or careers URL. | about $0.01 per call |
| [`workable/search`](../models/workable/search.md) | Discovery across employers. | about $0.002 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/board-job"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
