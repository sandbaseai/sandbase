# Workday API: 3 endpoints with pricing and code examples

Call 3 Workday endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`workday-jobs/get-job`](../models/workday-jobs/get-job.md) | With a pasted Workday posting URL, or career_site plus an external_path from search_jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=workday-jobs%2Fget-job#inspect) |
| [`workday/job`](../models/workday/job.md) | Get full details for a single job opening from a Workday careers site link, including the title, company, locations, and full description… | [variable (reference: $0.0004)](https://sandbaseai.github.io/cli/?model=workday%2Fjob#inspect) |
| [`workday/jobs`](../models/workday/jobs.md) | List open job postings from a company's Workday career site using its portal URL and optional keyword filters. | [variable (reference: $0.0008)](https://sandbaseai.github.io/cli/?model=workday%2Fjobs#inspect) |

## Quick start

[Preview `workday-jobs/get-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=workday-jobs%2Fget-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workday-jobs/get-job", "url": "https://ghr.wd1.myworkdayjobs.com/Lateral-US/job/Mercer-Island/Financial-Solutions-Advisor-Stage-II---Registration-Candidate--Evergreen-_24043384"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
