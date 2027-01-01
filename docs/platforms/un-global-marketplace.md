# UN Global Marketplace API: 5 endpoints with pricing and code examples

Call 5 UN Global Marketplace endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ungm/get-contract-award`](../models/ungm/get-contract-award.md) | After search_contract_awards, with a row's `contract_award_id`, or when given a `https://www.ungm.org/Public/ContractAward/<id>` URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ungm%2Fget-contract-award#inspect) |
| [`ungm/get-notice`](../models/ungm/get-notice.md) | After search_notices, with a row's `notice_id`, or when given a `https://www.ungm.org/Public/Notice/<id>` URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ungm%2Fget-notice#inspect) |
| [`ungm/search-contract-awards`](../models/ungm/search-contract-awards.md) | To find who won UN contracts, by supplier name, agency, country or award window; pass a row's `contract_award_id` to get_contract_award… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ungm%2Fsearch-contract-awards#inspect) |
| [`ungm/search-notices`](../models/ungm/search-notices.md) | Search active and expired UN procurement notices by agency, country, keyword, and UNSPSC code. Retrieve tender metadata, agency codes, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ungm%2Fsearch-notices#inspect) |
| [`ungm/search-unspsc`](../models/ungm/search-unspsc.md) | To turn a product or service keyword (`solar`, `vaccines`, `consulting`) into UNSPSC node ids before filtering search_notices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ungm%2Fsearch-unspsc#inspect) |

## Quick start

[Preview `ungm/get-contract-award` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ungm%2Fget-contract-award) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/get-contract-award", "contract_award": "160009"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
