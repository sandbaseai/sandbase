# CanadaBuys API: 3 endpoints with pricing and code examples

Call 3 CanadaBuys endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`canadabuys-canada-ca/get-tender`](../models/canadabuys-canada-ca/get-tender.md) | After search_open_tenders, or when a user pastes a https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=canadabuys-canada-ca%2Fget-tender#inspect) |
| [`canadabuys-canada-ca/search-awards`](../models/canadabuys-canada-ca/search-awards.md) | Who won federal contracts, for how much, from which department: competitive intelligence, supplier due diligence, spend by category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=canadabuys-canada-ca%2Fsearch-awards#inspect) |
| [`canadabuys-canada-ca/search-open-tenders`](../models/canadabuys-canada-ca/search-open-tenders.md) | Search active Government of Canada tender notices by keyword, region, commodity code, or date to retrieve bid metadata, closing times, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=canadabuys-canada-ca%2Fsearch-open-tenders#inspect) |

## Quick start

[Preview `canadabuys-canada-ca/get-tender` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=canadabuys-canada-ca%2Fget-tender) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "canadabuys-canada-ca/get-tender", "reference_number": "PW-23-01027079"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
