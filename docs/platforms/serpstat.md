# Serpstat API: 1 endpoints with pricing and code examples

Call 1 Serpstat endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`serpstat/backlinks-summary`](../models/serpstat/backlinks-summary.md) | Summarise a domain's backlink profile: Serpstat domain rank, referring domains, IPs and subnets, backlinks by type, and recent changes. | [variable (reference: $0.04)](https://sandbaseai.github.io/cli/?model=serpstat%2Fbacklinks-summary#inspect) |

## Quick start

[Preview `serpstat/backlinks-summary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=serpstat%2Fbacklinks-summary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "serpstat/backlinks-summary", "query": "serpstat.com"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
