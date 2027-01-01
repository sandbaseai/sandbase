# Brazil Supreme Federal Court API: 3 endpoints with pricing and code examples

Call 3 Brazil Supreme Federal Court endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stf-jus-br/get-decision`](../models/stf-jus-br/get-decision.md) | Fetching the full ementa, decision text, citations, and PDF links for a specific STF record ID returned by search_jurisprudence or… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=stf-jus-br%2Fget-decision#inspect) |
| [`stf-jus-br/list-sumulas`](../models/stf-jus-br/list-sumulas.md) | Retrieving binding precedents (Sumulas Vinculantes) or general STF Sumulas by topic or recency. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stf-jus-br%2Flist-sumulas#inspect) |
| [`stf-jus-br/search-jurisprudence`](../models/stf-jus-br/search-jurisprudence.md) | Searching Brazilian Supreme Federal Court case law, constitutional rulings, or decisions by keyword, justice (relator), or judgment date… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stf-jus-br%2Fsearch-jurisprudence#inspect) |

## Quick start

[Preview `stf-jus-br/get-decision` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stf-jus-br%2Fget-decision) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stf-jus-br/get-decision", "id": "seq-sumula823"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
