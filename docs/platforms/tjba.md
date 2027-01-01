# TJBA API: 4 endpoints with pricing and code examples

Call 4 TJBA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tjba-jus-br/get-decision`](../models/tjba-jus-br/get-decision.md) | Reading the complete text of a specific Bahia State Court of Justice ruling once you have its CNJ case number. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=tjba-jus-br%2Fget-decision#inspect) |
| [`tjba-jus-br/list-filters`](../models/tjba-jus-br/list-filters.md) | Looking up chamber_ids, class_ids, or rapporteur_ids before filtering TJBA jurisprudence searches. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=tjba-jus-br%2Flist-filters#inspect) |
| [`tjba-jus-br/list-news`](../models/tjba-jus-br/list-news.md) | Monitoring recent Bahia State Court of Justice news, rulings highlights, and institutional press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=tjba-jus-br%2Flist-news#inspect) |
| [`tjba-jus-br/search-decisions`](../models/tjba-jus-br/search-decisions.md) | Finding Bahia State Court of Justice precedents, rulings, and case numbers before reading full decision text with get_decision. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=tjba-jus-br%2Fsearch-decisions#inspect) |

## Quick start

[Preview `tjba-jus-br/get-decision` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tjba-jus-br%2Fget-decision) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tjba-jus-br/get-decision", "case_number": "0381118-53.2013.8.05.0001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
