# Mevzuat Turkey API: 2 endpoints with pricing and code examples

Call 2 Mevzuat Turkey endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mevzuat-gov-tr/get-legislation`](../models/mevzuat-gov-tr/get-legislation.md) | Get full text, titles, and document URLs for Turkish laws by legislation number, with options to filter by type, tertip, and character… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mevzuat-gov-tr%2Fget-legislation#inspect) |
| [`mevzuat-gov-tr/search-legislation`](../models/mevzuat-gov-tr/search-legislation.md) | Searching Turkish official legislation by keyword, legislation number, or type (Kanun, KHK, CumhurbaskanligiKararnameleri, etc.). | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mevzuat-gov-tr%2Fsearch-legislation#inspect) |

## Quick start

[Preview `mevzuat-gov-tr/get-legislation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mevzuat-gov-tr%2Fget-legislation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mevzuat-gov-tr/get-legislation", "mevzuat_no": "4857"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
