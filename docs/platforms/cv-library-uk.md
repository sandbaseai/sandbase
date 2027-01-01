# CV-Library UK API: 2 endpoints with pricing and code examples

Call 2 CV-Library UK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cv-library-co-uk/browse-category`](../models/cv-library-co-uk/browse-category.md) | Listing UK jobs from a canonical CV-Library role or sector landing page. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=cv-library-co-uk%2Fbrowse-category#inspect) |
| [`cv-library-co-uk/get-job`](../models/cv-library-co-uk/get-job.md) | Reading the full description, employer, location, and salary of a specific CV-Library job posting. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=cv-library-co-uk%2Fget-job#inspect) |

## Quick start

[Preview `cv-library-co-uk/browse-category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cv-library-co-uk%2Fbrowse-category) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cv-library-co-uk/browse-category", "slug": "software-engineer"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
