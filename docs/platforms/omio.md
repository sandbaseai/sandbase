# Omio API: 1 endpoints with pricing and code examples

Call 1 Omio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`omio/search`](../models/omio/search.md) | Search multi-modal transit options across trains, buses, and flights using departure and arrival place identifiers and travel dates. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=omio%2Fsearch#inspect) |

## Quick start

[Preview `omio/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=omio%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
outbound=$(date -ud '+14 days' +%F 2>/dev/null || date -u -v+14d +%F) &&
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "omio/search", "departure_id": "376217", "arrival_id": "376946", "outbound_date": "'"$outbound"'"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
