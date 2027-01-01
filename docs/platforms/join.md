# JOIN API: 4 endpoints with pricing and code examples

Call 4 JOIN endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`join/categories`](../models/join/categories.md) | To find category ids for jobs, or to name the category ids in jobs aggregations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=join%2Fcategories#inspect) |
| [`join/company`](../models/join/company.md) | To resolve an employer slug (the segment after join.com/companies/) to its numeric company id and city ids before listing jobs, or to read… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=join%2Fcompany#inspect) |
| [`join/job`](../models/join/job.md) | When you have a job id or last_id from jobs, or a pasted ad URL (join.com/companies/<slug>/<id_param> or join.com/jobs/<last_id>), and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=join%2Fjob#inspect) |
| [`join/jobs`](../models/join/jobs.md) | Start here with an employer slug (or company_id from company) to enumerate its openings; pass next_page back as page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=join%2Fjobs#inspect) |

## Quick start

[Preview `join/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=join%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "join/categories", "company_slug": "accenture"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
