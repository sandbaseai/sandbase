# Parkopedia parking API: 3 endpoints with pricing and code examples

Call 3 Parkopedia parking endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`parkopedia/lot`](../models/parkopedia/lot.md) | Refresh a known lot (hygiene on an existing book) from the lot_id a search or match returned, or read a Parkopedia lot page someone pasted. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=parkopedia%2Flot#inspect) |
| [`parkopedia/match-lot`](../models/parkopedia/match-lot.md) | Bulk hygiene or enrichment of a list of known lots (address and/or coordinate, optionally the lot name): one call per lot returns the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=parkopedia%2Fmatch-lot#inspect) |
| [`parkopedia/search-parking`](../models/parkopedia/search-parking.md) | List the lots near a place with their operators, sizes and rates, or sweep an area for expansion research; use match_lot to confirm one… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=parkopedia%2Fsearch-parking#inspect) |

## Quick start

[Preview `parkopedia/lot` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=parkopedia%2Flot) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "parkopedia/lot", "lot_id": "176308"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
