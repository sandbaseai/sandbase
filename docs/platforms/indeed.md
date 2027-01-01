# Indeed API: 4 endpoints with pricing and code examples

Call 4 Indeed endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`indeed/company-profile`](../models/indeed/company-profile.md) | Get an Indeed company profile: overview, employee reviews, ratings by category, salaries by role and interview insights, for employer… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=indeed%2Fcompany-profile#inspect) |
| [`indeed/company-reviews`](../models/indeed/company-reviews.md) | List employee reviews for an employer on Indeed using a company name or URL. Returns review ratings, text, reviewer roles, locations, and… | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=indeed%2Fcompany-reviews#inspect) |
| [`indeed/job`](../models/indeed/job.md) | Look up full details for a single Indeed job listing using its URL or 16-character job key. | [variable (reference: $0.00085)](https://sandbaseai.github.io/cli/?model=indeed%2Fjob#inspect) |
| [`indeed/jobs`](../models/indeed/jobs.md) | Search Indeed job listings by keyword and location, with title, company, location, salary, job type and posting date. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=indeed%2Fjobs#inspect) |

## Quick start

[Preview `indeed/company-profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=indeed%2Fcompany-profile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "indeed/company-profile", "company": "stripe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
