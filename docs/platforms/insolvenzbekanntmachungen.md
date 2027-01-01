# Insolvenzbekanntmachungen API: 3 endpoints with pricing and code examples

Call 3 Insolvenzbekanntmachungen endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`neu-insolvenzbekanntmachungen-de/get-case-notices`](../models/neu-insolvenzbekanntmachungen-de/get-case-notices.md) | You have a file number from search_notices (or from a notice) and need the published decision texts of that case: opening orders,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=neu-insolvenzbekanntmachungen-de%2Fget-case-notices#inspect) |
| [`neu-insolvenzbekanntmachungen-de/list-courts`](../models/neu-insolvenzbekanntmachungen-de/list-courts.md) | You need a court code (gericht) or register court code for search_notices / get_case_notices, or want to map a displayed court name to its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=neu-insolvenzbekanntmachungen-de%2Flist-courts#inspect) |
| [`neu-insolvenzbekanntmachungen-de/search-notices`](../models/neu-insolvenzbekanntmachungen-de/search-notices.md) | You want the recent notices of an insolvency court or state, or need to find the file number (Aktenzeichen) and court of a debtor, company… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=neu-insolvenzbekanntmachungen-de%2Fsearch-notices#inspect) |

## Quick start

[Preview `neu-insolvenzbekanntmachungen-de/get-case-notices` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=neu-insolvenzbekanntmachungen-de%2Fget-case-notices) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "neu-insolvenzbekanntmachungen-de/get-case-notices", "aktenzeichen": "36a IN 6130/23"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
