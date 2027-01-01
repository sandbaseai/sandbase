# USTR API: 3 endpoints with pricing and code examples

Call 3 USTR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ustr/get-document`](../models/ustr/get-document.md) | Reading the full text of a specific ustr.gov press release, trade agreement overview, or tariff action page. | variable (reference: $0.002) |
| [`ustr/list-free-trade-agreements`](../models/ustr/list-free-trade-agreements.md) | Listing bilateral and regional US Free Trade Agreements such as USMCA, KORUS, and CAFTA-DR. | variable (reference: $0.002) |
| [`ustr/list-press-releases`](../models/ustr/list-press-releases.md) | Tracking latest Office of the US Trade Representative press releases, tariff announcements, and trade policy statements. | variable (reference: $0.002) |

## Quick start

[Preview `ustr/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ustr%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ustr/get-document", "url": "https://ustr.gov/trade-agreements/free-trade-agreements/united-states-mexico-canada-agreement"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
