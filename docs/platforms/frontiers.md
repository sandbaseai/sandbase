# Frontiers API: 2 endpoints with pricing and code examples

Call 2 Frontiers endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`frontiersin/get-article`](../models/frontiersin/get-article.md) | To read a Frontiers paper's actual text (methods, cohort design, results, evaluation), quote it, or cite it formally, given any… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=frontiersin%2Fget-article#inspect) |
| [`frontiersin/get-research-topic`](../models/frontiersin/get-research-topic.md) | To see what a Frontiers Research Topic covers and which articles it contains, given a /research-topics/{id}/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=frontiersin%2Fget-research-topic#inspect) |

## Quick start

[Preview `frontiersin/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=frontiersin%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "frontiersin/get-article", "doi": "10.3389/fnbeh.2023.1143720"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
