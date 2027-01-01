# TenderNed API: 8 endpoints with pricing and code examples

Call 8 TenderNed endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tenderned-nl/get-notice`](../models/tenderned-nl/get-notice.md) | Pass `publication_id` from a search_notices row or the public URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Fget-notice#inspect) |
| [`tenderned-nl/get-notice-documents`](../models/tenderned-nl/get-notice-documents.md) | After get_notice, when the caller needs the tender documents. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Fget-notice-documents#inspect) |
| [`tenderned-nl/get-notice-questions`](../models/tenderned-nl/get-notice-questions.md) | After get_notice for notices with an open or completed question round. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Fget-notice-questions#inspect) |
| [`tenderned-nl/get-planned-procurement`](../models/tenderned-nl/get-planned-procurement.md) | Pass `id` from a list_planned_procurements row. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Fget-planned-procurement#inspect) |
| [`tenderned-nl/list-nuts-codes`](../models/tenderned-nl/list-nuts-codes.md) | To translate a municipality or region name into the `nuts_codes` value search_notices expects (a NUTS3 code such as `NL32B`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Flist-nuts-codes#inspect) |
| [`tenderned-nl/list-planned-procurements`](../models/tenderned-nl/list-planned-procurements.md) | To see upcoming (not yet published) procurements. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Flist-planned-procurements#inspect) |
| [`tenderned-nl/lookup-contracting-authorities`](../models/tenderned-nl/lookup-contracting-authorities.md) | To resolve a buyer name (`gemeente Utrecht`, `Rijkswaterstaat`) to `authority_id` values for search_notices.authority_ids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Flookup-contracting-authorities#inspect) |
| [`tenderned-nl/search-notices`](../models/tenderned-nl/search-notices.md) | Start here. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tenderned-nl%2Fsearch-notices#inspect) |

## Quick start

[Preview `tenderned-nl/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tenderned-nl%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tenderned-nl/get-notice", "publication_id": "443070"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
