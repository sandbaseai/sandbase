# Bahrain Tender Board API: 6 endpoints with pricing and code examples

Call 6 Bahrain Tender Board endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tenderboard-gov-bh/get-opened-bids`](../models/tenderboard-gov-bh/get-opened-bids.md) | After search_opened_bids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderboard-gov-bh%2Fget-opened-bids#inspect) |
| [`tenderboard-gov-bh/get-tender`](../models/tenderboard-gov-bh/get-tender.md) | When you have a Tender Board number from search_tenders or search_opened_bids (or a pasted /TenderDetails/?id= URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderboard-gov-bh%2Fget-tender#inspect) |
| [`tenderboard-gov-bh/list-award-reports`](../models/tenderboard-gov-bh/list-award-reports.md) | To locate the award report covering a tender's award month (for T78717(20) that is the April 2025 report). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderboard-gov-bh%2Flist-award-reports#inspect) |
| [`tenderboard-gov-bh/list-purchasing-authorities`](../models/tenderboard-gov-bh/list-purchasing-authorities.md) | To get the exact 'ministry' string for search_tenders and search_opened_bids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderboard-gov-bh%2Flist-purchasing-authorities#inspect) |
| [`tenderboard-gov-bh/search-opened-bids`](../models/tenderboard-gov-bh/search-opened-bids.md) | To find who bid on a tender and at what price: search here, then call get_opened_bids with the row's tender_id (New-era rows). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderboard-gov-bh%2Fsearch-opened-bids#inspect) |
| [`tenderboard-gov-bh/search-tenders`](../models/tenderboard-gov-bh/search-tenders.md) | Start here to find a tender by keyword or purchasing authority; archived covers tenders whose closing date has passed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderboard-gov-bh%2Fsearch-tenders#inspect) |

## Quick start

[Preview `tenderboard-gov-bh/get-opened-bids` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tenderboard-gov-bh%2Fget-opened-bids) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tenderboard-gov-bh/get-opened-bids", "tender_id": "55/2025/BTB (T78717(20))"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
