# ResearchGate API: 1 endpoints with pricing and code examples

Call 1 ResearchGate endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`researchgate/publications`](../models/researchgate/publications.md) | Search for research papers, books, and articles on ResearchGate using text queries and boolean operators. Returns titles, author details,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=researchgate%2Fpublications#inspect) |

## Quick start

[Preview `researchgate/publications` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=researchgate%2Fpublications) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "researchgate/publications", "q": "Coffee"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
