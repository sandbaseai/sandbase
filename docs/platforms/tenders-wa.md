# Tenders WA API: 7 endpoints with pricing and code examples

Call 7 Tenders WA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tenders-wa-gov-au/get-contract`](../models/tenders-wa-gov-au/get-contract.md) | After list_contracts, search_contracts or get_tender (awarded), to read who won, for how much and for how long. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Fget-contract#inspect) |
| [`tenders-wa-gov-au/get-tender`](../models/tenders-wa-gov-au/get-tender.md) | After list_tenders or search_tenders, to read one notice in full: closing time, briefing requirement, documents, description. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Fget-tender#inspect) |
| [`tenders-wa-gov-au/list-contracts`](../models/tenders-wa-gov-au/list-contracts.md) | To see recently awarded WA government contracts without a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Flist-contracts#inspect) |
| [`tenders-wa-gov-au/list-tenders`](../models/tenders-wa-gov-au/list-tenders.md) | To see what is currently open, new, recently closed or awarded across all WA agencies without a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Flist-tenders#inspect) |
| [`tenders-wa-gov-au/lookups`](../models/tenders-wa-gov-au/lookups.md) | To resolve an agency or region name to the id search_tenders / search_contracts expect. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Flookups#inspect) |
| [`tenders-wa-gov-au/search-contracts`](../models/tenders-wa-gov-au/search-contracts.md) | Search awarded WA government contracts by keywords, values, dates, or agency IDs. Get summaries with award dates, total values, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Fsearch-contracts#inspect) |
| [`tenders-wa-gov-au/search-tenders`](../models/tenders-wa-gov-au/search-tenders.md) | Search Western Australian government tender notices by keywords, dates, region, agency, or UNSPSC code to retrieve matching procurement… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenders-wa-gov-au%2Fsearch-tenders#inspect) |

## Quick start

[Preview `tenders-wa-gov-au/get-contract` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tenders-wa-gov-au%2Fget-contract) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tenders-wa-gov-au/get-contract", "contract_id": "142413"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
