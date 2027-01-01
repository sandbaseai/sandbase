# GovTribe API: 4 endpoints with pricing and code examples

Call 4 GovTribe endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`govtribe/get-award`](../models/govtribe/get-award.md) | You have a govtribe.com/award/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govtribe%2Fget-award#inspect) |
| [`govtribe/get-opportunity`](../models/govtribe/get-opportunity.md) | You have a govtribe.com/opportunity/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govtribe%2Fget-opportunity#inspect) |
| [`govtribe/get-vendor`](../models/govtribe/get-vendor.md) | You have a govtribe.com/vendors/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govtribe%2Fget-vendor#inspect) |
| [`govtribe/list-opportunities`](../models/govtribe/list-opportunities.md) | Browse current federal opportunities or recent awards in an industry (NAICS), product or service category (PSC) or agency; then call… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=govtribe%2Flist-opportunities#inspect) |

## Quick start

[Preview `govtribe/get-award` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=govtribe%2Fget-award) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "govtribe/get-award", "url": "https://govtribe.com/award/federal-idv-award/indefinite-delivery-contract-spe2dp17d0012"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
