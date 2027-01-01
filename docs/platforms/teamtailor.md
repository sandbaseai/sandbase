# Teamtailor API: 4 endpoints with pricing and code examples

Call 4 Teamtailor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`teamtailor/application-form`](../models/teamtailor/application-form.md) | To see what an applicant must provide for a job (fields, CV requirement, screening questions, consents) or to verify the application… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=teamtailor%2Fapplication-form#inspect) |
| [`teamtailor/facets`](../models/teamtailor/facets.md) | To discover the exact department, role, country and location values jobs accepts, and the number of openings, before or instead of listing… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=teamtailor%2Ffacets#inspect) |
| [`teamtailor/job`](../models/teamtailor/job.md) | When you have a job id from jobs or a pasted job URL and need the full description, the employment type, remote eligibility or the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=teamtailor%2Fjob#inspect) |
| [`teamtailor/jobs`](../models/teamtailor/jobs.md) | Start here with a tenant to enumerate or filter an employer's openings with id, title, URL, publication date, department, role, remote… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=teamtailor%2Fjobs#inspect) |

## Quick start

[Preview `teamtailor/application-form` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=teamtailor%2Fapplication-form) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "teamtailor/application-form", "job_id": "8426617", "tenant": "cameramatics-1639649453"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
