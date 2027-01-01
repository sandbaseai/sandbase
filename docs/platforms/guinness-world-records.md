# Guinness World Records API: 3 endpoints with pricing and code examples

Call 3 Guinness World Records endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`guinnessworldrecords/get-record`](../models/guinnessworldrecords/get-record.md) | Reading the official holder, measurement, location, date, and description of a specific Guinness World Record. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=guinnessworldrecords%2Fget-record#inspect) |
| [`guinnessworldrecords/list-categories`](../models/guinnessworldrecords/list-categories.md) | Discovering official Guinness World Records categories and how many records exist per category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=guinnessworldrecords%2Flist-categories#inspect) |
| [`guinnessworldrecords/search-records`](../models/guinnessworldrecords/search-records.md) | Finding official world record titles, slugs, URLs, and statuses matching a topic or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=guinnessworldrecords%2Fsearch-records#inspect) |

## Quick start

[Preview `guinnessworldrecords/get-record` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=guinnessworldrecords%2Fget-record) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "guinnessworldrecords/get-record", "slug": "tallest-man-ever"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
