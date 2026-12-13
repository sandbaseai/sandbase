# Upspring API: 3 endpoints with pricing and code examples

Call 3 Upspring endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`upspring/advertisers-request`](../models/upspring/advertisers-request.md) | Use when advertisers/brief answers not found or status unavailable for an advertiser id you know exists: asks Upspring to source it, then… | $0.001 per call |
| [`upspring/taxonomy-vertical`](../models/upspring/taxonomy-vertical.md) | Use, free, before filtering ads by persona, hook or another dimension: lists the valid ids in one vertical. | $0.001 per call |
| [`upspring/taxonomy-verticals`](../models/upspring/taxonomy-verticals.md) | Use first, free, to learn the vertical and category ids the ads and advertiser filters accept. | $0.001 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/advertisers-request", "id": "<id>"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
