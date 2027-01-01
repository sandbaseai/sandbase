# Alberta Purchasing Connection API: 5 endpoints with pricing and code examples

Call 5 Alberta Purchasing Connection endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`purchasing-alberta-ca/get-posting`](../models/purchasing-alberta-ca/get-posting.md) | After search_postings, or when a user pastes a https://purchasing.alberta.ca/posting/AB-YYYY-NNNNN link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=purchasing-alberta-ca%2Fget-posting#inspect) |
| [`purchasing-alberta-ca/list-codes`](../models/purchasing-alberta-ca/list-codes.md) | Pull lookup code tables and filter values used across the Alberta Purchasing Connection platform by specifying a category parameter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=purchasing-alberta-ca%2Flist-codes#inspect) |
| [`purchasing-alberta-ca/list-organizations`](../models/purchasing-alberta-ca/list-organizations.md) | Find the exact organization name or id to filter search_postings, or to resolve a posting's contracting_organization_id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=purchasing-alberta-ca%2Flist-organizations#inspect) |
| [`purchasing-alberta-ca/search-postings`](../models/purchasing-alberta-ca/search-postings.md) | Discover tenders, notices and awards; take `reference_number` into `get_posting`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=purchasing-alberta-ca%2Fsearch-postings#inspect) |
| [`purchasing-alberta-ca/search-unspsc-codes`](../models/purchasing-alberta-ca/search-unspsc-codes.md) | Find UNSPSC codes for a product or service area before filtering search_postings, or expand a code seen in a posting. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=purchasing-alberta-ca%2Fsearch-unspsc-codes#inspect) |

## Quick start

[Preview `purchasing-alberta-ca/get-posting` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=purchasing-alberta-ca%2Fget-posting) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "purchasing-alberta-ca/get-posting", "reference_number": "AB-2026-06670"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
