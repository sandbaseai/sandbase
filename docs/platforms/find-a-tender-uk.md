# Find a Tender UK API: 7 endpoints with pricing and code examples

Call 7 Find a Tender UK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`find-tender-service-gov-uk/get-notice`](../models/find-tender-service-gov-uk/get-notice.md) | You have a notice id (nnnnnn-yyyy, or the printed '2026/S 000-090240' form) or a pasted /Notice/ URL and need the structured notice. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Fget-notice#inspect) |
| [`find-tender-service-gov-uk/get-procurement`](../models/find-tender-service-gov-uk/get-procurement.md) | You have an ocid from search_opportunities, list_notices or a pasted /procurement/ URL and want the current state and the notice history… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Fget-procurement#inspect) |
| [`find-tender-service-gov-uk/list-notices`](../models/find-tender-service-gov-uk/list-notices.md) | Bulk or incremental monitoring of UK above-threshold procurement notices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Flist-notices#inspect) |
| [`find-tender-service-gov-uk/search-commercial-tools`](../models/find-tender-service-gov-uk/search-commercial-tools.md) | Find frameworks or dynamic markets to join, by keyword, tool type, status or whether other authorities may use them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Fsearch-commercial-tools#inspect) |
| [`find-tender-service-gov-uk/search-contracts`](../models/find-tender-service-gov-uk/search-contracts.md) | Find who won what: competitor and incumbent research by keyword, authority, CPV or value. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Fsearch-contracts#inspect) |
| [`find-tender-service-gov-uk/search-opportunities`](../models/find-tender-service-gov-uk/search-opportunities.md) | Supplier opportunity screening by keyword, status, CPV, value range, authority type or SME/VCSE suitability. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Fsearch-opportunities#inspect) |
| [`find-tender-service-gov-uk/suggest-cpv`](../models/find-tender-service-gov-uk/suggest-cpv.md) | Turn a product or service phrase into CPV codes for the cpv_codes filter of the search functions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=find-tender-service-gov-uk%2Fsuggest-cpv#inspect) |

## Quick start

[Preview `find-tender-service-gov-uk/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=find-tender-service-gov-uk%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "find-tender-service-gov-uk/get-notice", "notice_id": "122421-2026"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
