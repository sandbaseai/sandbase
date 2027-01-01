# INPI API: 7 endpoints with pricing and code examples

Call 7 INPI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`inpi/get-company`](../models/inpi/get-company.md) | When the 9-digit SIREN is known (from search_companies or a trademark holder's identifier). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fget-company#inspect) |
| [`inpi/get-design`](../models/inpi/get-design.md) | When a design id from search_designs is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fget-design#inspect) |
| [`inpi/get-patent`](../models/inpi/get-patent.md) | When the publication number with its country prefix is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fget-patent#inspect) |
| [`inpi/get-trademarks`](../models/inpi/get-trademarks.md) | After search_trademarks, or when the office code + application number is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fget-trademarks#inspect) |
| [`inpi/search-designs`](../models/inpi/search-designs.md) | Find designs by product name or applicant; chain `items[].id` into get_design. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fsearch-designs#inspect) |
| [`inpi/search-patents`](../models/inpi/search-patents.md) | Find patents by keyword, applicant or inventor; chain `items[].id` into get_patent. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fsearch-patents#inspect) |
| [`inpi/search-trademarks`](../models/inpi/search-trademarks.md) | Search French, EU, and WIPO trademarks by mark name or keyword with filters for Nice classes, offices, and statuses to retrieve matching… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=inpi%2Fsearch-trademarks#inspect) |

## Quick start

[Preview `inpi/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=inpi%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inpi/get-company", "siren": "900088022"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
