# FCCID.io RF Hardware Registry API: 4 endpoints with pricing and code examples

Call 4 FCCID.io RF Hardware Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fccid/get-fcc-id`](../models/fccid/get-fcc-id.md) | Inspecting hardware specifications, model numbers, and RF frequency bands for a known FCC ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fccid%2Fget-fcc-id#inspect) |
| [`fccid/get-grantee`](../models/fccid/get-grantee.md) | Listing hardware products filed by a specific manufacturer's FCC grantee code. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fccid%2Fget-grantee#inspect) |
| [`fccid/list-recent-filings`](../models/fccid/list-recent-filings.md) | Monitoring newly certified wireless hardware, Bluetooth/Wi-Fi devices, and recent FCC ID filings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fccid%2Flist-recent-filings#inspect) |
| [`fccid/search-by-frequency`](../models/fccid/search-by-frequency.md) | Search FCC ID certified wireless devices by radio frequency spectrum. Query registered hardware using lower and upper frequency bounds in… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fccid%2Fsearch-by-frequency#inspect) |

## Quick start

[Preview `fccid/get-fcc-id` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fccid%2Fget-fcc-id) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fccid/get-fcc-id", "fcc_id": "BCG-E8430A"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
