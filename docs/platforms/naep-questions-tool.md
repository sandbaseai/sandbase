# NAEP Questions Tool API: 3 endpoints with pricing and code examples

Call 3 NAEP Questions Tool endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nationsreportcard/get-item`](../models/nationsreportcard/get-item.md) | Reading a NAEP test question found with search_items, with its answer key, rubric, student work and how students nationally performed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nationsreportcard%2Fget-item#inspect) |
| [`nationsreportcard/list-subjects`](../models/nationsreportcard/list-subjects.md) | Before search_items, to learn which subjects, grades, years and content areas have released NAEP questions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nationsreportcard%2Flist-subjects#inspect) |
| [`nationsreportcard/search-items`](../models/nationsreportcard/search-items.md) | Finding NAEP test questions for practice, assessment design or curriculum alignment by subject, grade, year, topic or difficulty, before… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nationsreportcard%2Fsearch-items#inspect) |

## Quick start

[Preview `nationsreportcard/get-item` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nationsreportcard%2Fget-item) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nationsreportcard/get-item", "id": 90183}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
