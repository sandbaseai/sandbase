# Texas Comptroller API: 6 endpoints with pricing and code examples

Call 6 Texas Comptroller endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`comptroller-texas/get-franchise-account`](../models/comptroller-texas/get-franchise-account.md) | The taxpayer_id comes from search_franchise_entities (or from a pasted account-status URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comptroller-texas%2Fget-franchise-account#inspect) |
| [`comptroller-texas/get-sales-tax-permit-holder`](../models/comptroller-texas/get-sales-tax-permit-holder.md) | Confirm the sales tax permit record behind a taxpayer_id from any search; use list_sales_tax_locations for the permitted outlets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comptroller-texas%2Fget-sales-tax-permit-holder#inspect) |
| [`comptroller-texas/list-sales-tax-locations`](../models/comptroller-texas/list-sales-tax-locations.md) | After search_sales_tax_permits or get_sales_tax_permit_holder, to list every store, office or outlet a business holds a Texas sales tax… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comptroller-texas%2Flist-sales-tax-locations#inspect) |
| [`comptroller-texas/search-franchise-entities`](../models/comptroller-texas/search-franchise-entities.md) | Start here to find the 11-digit taxpayer_id of a Texas LLC, corporation or partnership; pass it to get_franchise_account for status,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comptroller-texas%2Fsearch-franchise-entities#inspect) |
| [`comptroller-texas/search-sales-tax-locations`](../models/comptroller-texas/search-sales-tax-locations.md) | Find which businesses hold sales tax permits in a ZIP code, or locate a store by its trade name when the legal name is unknown; chain… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comptroller-texas%2Fsearch-sales-tax-locations#inspect) |
| [`comptroller-texas/search-sales-tax-permits`](../models/comptroller-texas/search-sales-tax-permits.md) | Find sole proprietors, out-of-state sellers and other permit holders that are not in the franchise tax register, or confirm a business… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comptroller-texas%2Fsearch-sales-tax-permits#inspect) |

## Quick start

[Preview `comptroller-texas/get-franchise-account` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=comptroller-texas%2Fget-franchise-account) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "comptroller-texas/get-franchise-account", "taxpayer_id": "32090340699"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
