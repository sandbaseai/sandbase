# Taiwan Government e-Procurement API: 5 endpoints with pricing and code examples

Call 5 Taiwan Government e-Procurement endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`web-pcc-gov-tw/award-detail`](../models/web-pcc-gov-tw/award-detail.md) | After search_awards, to read one award or failed-to-award notice by its base64 pk and kind (or a pasted QueryAtmAwardDetail / urlSelector… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=web-pcc-gov-tw%2Faward-detail#inspect) |
| [`web-pcc-gov-tw/lookup-agency`](../models/web-pcc-gov-tw/lookup-agency.md) | To find the org_id for search_tenders / search_awards when you know an agency's name, or to list the subordinate units of a parent code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=web-pcc-gov-tw%2Flookup-agency#inspect) |
| [`web-pcc-gov-tw/search-awards`](../models/web-pcc-gov-tw/search-awards.md) | Finding who won Taiwan public contracts, by keyword, agency, vendor tax id or date window; then call award_detail with a result's pk and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=web-pcc-gov-tw%2Fsearch-awards#inspect) |
| [`web-pcc-gov-tw/search-tenders`](../models/web-pcc-gov-tw/search-tenders.md) | Finding Taiwan public tenders by keyword, agency or case number, or listing notices published in a date window; then call tender_detail… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=web-pcc-gov-tw%2Fsearch-tenders#inspect) |
| [`web-pcc-gov-tw/tender-detail`](../models/web-pcc-gov-tw/tender-detail.md) | After search_tenders, to read one tender notice by its base64 pk (or a pasted searchTenderDetail / urlSelector tpam URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=web-pcc-gov-tw%2Ftender-detail#inspect) |

## Quick start

[Preview `web-pcc-gov-tw/award-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=web-pcc-gov-tw%2Faward-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "web-pcc-gov-tw/award-detail", "pk": "NzEyOTE3MjM="}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
