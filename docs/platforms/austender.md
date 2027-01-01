# AusTender API: 3 endpoints with pricing and code examples

Call 3 AusTender endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tenders-gov-au/atm-search`](../models/tenders-gov-au/atm-search.md) | Search Australian open procurement opportunities using keyword queries with page and sort controls to retrieve current tender notices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-gov-au%2Fatm-search#inspect) |
| [`tenders-gov-au/contract-detail`](../models/tenders-gov-au/contract-detail.md) | Pass a `cn_id` such as `CN4279555` (amendments like `CN4111658-A1` are their own ids). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-gov-au%2Fcontract-detail#inspect) |
| [`tenders-gov-au/contracts-by-date`](../models/tenders-gov-au/contracts-by-date.md) | Use for 'what was published/started/ends between X and Y'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-gov-au%2Fcontracts-by-date#inspect) |

## Quick start

[Preview `tenders-gov-au/atm-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tenders-gov-au%2Fatm-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tenders-gov-au/atm-search"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
