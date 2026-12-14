# UN Global Marketplace API: 5 endpoints with pricing and code examples

Call 5 UN Global Marketplace endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ungm/get-contract-award`](../models/ungm/get-contract-award.md) | After search_contract_awards, with a row's `contract_award_id`, or when given a `https://www.ungm.org/Public/ContractAward/<id>` URL. | about $0.01 per call |
| [`ungm/get-notice`](../models/ungm/get-notice.md) | After search_notices, with a row's `notice_id`, or when given a `https://www.ungm.org/Public/Notice/<id>` URL. | about $0.01 per call |
| [`ungm/search-contract-awards`](../models/ungm/search-contract-awards.md) | To find who won UN contracts, by supplier name, agency, country or award window; pass a row's `contract_award_id` to get_contract_award… | about $0.01 per call |
| [`ungm/search-notices`](../models/ungm/search-notices.md) | Start here to find open UN tenders by keyword, agency (e.g. | about $0.01 per call |
| [`ungm/search-unspsc`](../models/ungm/search-unspsc.md) | To turn a product or service keyword (`solar`, `vaccines`, `consulting`) into UNSPSC node ids before filtering search_notices. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/get-contract-award", "contract_award": "160009"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
