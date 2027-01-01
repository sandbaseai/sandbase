# Redfin API: 2 endpoints with pricing and code examples

Call 2 Redfin endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`redfin/property`](../models/redfin/property.md) | Fetch full details for a single Redfin home by its listing URL (price, beds, baths, square feet, address, listing agent, description and… | [variable (reference: $0.0008)](https://sandbaseai.github.io/cli/?model=redfin%2Fproperty#inspect) |
| [`redfin/search`](../models/redfin/search.md) | Search Redfin home listings by region, map bounds or search URL with price, beds, baths, size, status and property type filters, returning… | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=redfin%2Fsearch#inspect) |

## Quick start

[Preview `redfin/property` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=redfin%2Fproperty) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "redfin/property", "url": "https://www.redfin.com/TX/Austin/1819-Village-Oak-Ct-78704/home/30981993"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
