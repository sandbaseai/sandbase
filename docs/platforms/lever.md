# Lever API: 3 endpoints with pricing and code examples

Call 3 Lever endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lever/facets`](../models/lever/facets.md) | Before filtering with `postings`, to learn which departments, teams and locations a company's board actually uses and how many openings… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lever%2Ffacets#inspect) |
| [`lever/posting`](../models/lever/posting.md) | Fetch the complete text of a posting whose id came from `postings` or from a jobs.lever.co URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lever%2Fposting#inspect) |
| [`lever/postings`](../models/lever/postings.md) | Enumerate or filter a company's openings when you know its Lever board slug (the <company> in https://jobs.lever.co/<company>). | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=lever%2Fpostings#inspect) |

## Quick start

[Preview `lever/facets` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lever%2Ffacets) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lever/facets", "company": "leverdemo-8"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
