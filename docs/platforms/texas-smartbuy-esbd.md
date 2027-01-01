# Texas SmartBuy ESBD API: 8 endpoints with pricing and code examples

Call 8 Texas SmartBuy ESBD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`txsmartbuy/get-award`](../models/txsmartbuy/get-award.md) | Reading a buy-order award returned by search_awards. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Fget-award#inspect) |
| [`txsmartbuy/get-grant`](../models/txsmartbuy/get-grant.md) | Reading a grant opportunity returned by search_grants. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Fget-grant#inspect) |
| [`txsmartbuy/get-solicitation`](../models/txsmartbuy/get-solicitation.md) | Reading the full notice and attachment links for an id returned by search_solicitations or found in an ESBD URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Fget-solicitation#inspect) |
| [`txsmartbuy/list-agencies`](../models/txsmartbuy/list-agencies.md) | Resolving an agency name to the agency_number search_solicitations and search_awards take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Flist-agencies#inspect) |
| [`txsmartbuy/list-nigp-codes`](../models/txsmartbuy/list-nigp-codes.md) | Validating or completing a NIGP code for the nigp_code filter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Flist-nigp-codes#inspect) |
| [`txsmartbuy/search-awards`](../models/txsmartbuy/search-awards.md) | Finding Texas agency buy-order awards and vendors; follow with get_award for notes and attachments. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Fsearch-awards#inspect) |
| [`txsmartbuy/search-grants`](../models/txsmartbuy/search-grants.md) | Finding Texas state grant opportunities and their grant numbers before calling get_grant; the facets in the output give the ids the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Fsearch-grants#inspect) |
| [`txsmartbuy/search-solicitations`](../models/txsmartbuy/search-solicitations.md) | Finding Texas state procurement opportunities and their public ids before calling get_solicitation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=txsmartbuy%2Fsearch-solicitations#inspect) |

## Quick start

[Preview `txsmartbuy/get-award` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=txsmartbuy%2Fget-award) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "txsmartbuy/get-award", "po_number": "EF067992"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
