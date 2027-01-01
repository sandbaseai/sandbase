# Harris County Clerk API: 5 endpoints with pricing and code examples

Call 5 Harris County Clerk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cclerk-hctx/get-foreclosure-notice`](../models/cclerk-hctx/get-foreclosure-notice.md) | You have a foreclosure notice document id and need its dates and PDF link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cclerk-hctx%2Fget-foreclosure-notice#inspect) |
| [`cclerk-hctx/get-real-property-record`](../models/cclerk-hctx/get-real-property-record.md) | You have a Harris County Clerk file number and need the indexed recording. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cclerk-hctx%2Fget-real-property-record#inspect) |
| [`cclerk-hctx/list-instrument-types`](../models/cclerk-hctx/list-instrument-types.md) | You need the exact instrument type code for `search_real_property` or want to decode a code in a record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cclerk-hctx%2Flist-instrument-types#inspect) |
| [`cclerk-hctx/search-foreclosure-notices`](../models/cclerk-hctx/search-foreclosure-notices.md) | You need the list of trustee sale notices for a Harris County sale month (first Tuesday sales) or the notices filed in a month. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cclerk-hctx%2Fsearch-foreclosure-notices#inspect) |
| [`cclerk-hctx/search-real-property`](../models/cclerk-hctx/search-real-property.md) | You need recorded real property instruments in Harris County, Texas (Houston) by date, party name, instrument type or legal description;… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cclerk-hctx%2Fsearch-real-property#inspect) |

## Quick start

[Preview `cclerk-hctx/get-foreclosure-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cclerk-hctx%2Fget-foreclosure-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cclerk-hctx/get-foreclosure-notice", "document_id": "FRCL-2025-4592"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
