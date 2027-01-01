# bioRxiv & medRxiv API: 2 endpoints with pricing and code examples

Call 2 bioRxiv & medRxiv endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`biorxiv/get-preprint`](../models/biorxiv/get-preprint.md) | Use when you have a bioRxiv or medRxiv DOI and need its title, authors, abstract, category, license, JATS XML link and version history. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=biorxiv%2Fget-preprint#inspect) |
| [`biorxiv/get-published-version`](../models/biorxiv/get-published-version.md) | Use when you have a preprint DOI and want to check whether it was published in a journal and get the published DOI and journal name. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=biorxiv%2Fget-published-version#inspect) |

## Quick start

[Preview `biorxiv/get-preprint` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=biorxiv%2Fget-preprint) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "biorxiv/get-preprint", "doi": "10.1101/2024.12.31.630767"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
