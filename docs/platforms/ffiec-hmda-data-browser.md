# FFIEC HMDA Data Browser API: 5 endpoints with pricing and code examples

Call 5 FFIEC HMDA Data Browser endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ffiec-cfpb/aggregations`](../models/ffiec-cfpb/aggregations.md) | Counts and sums by action taken (or any other data filter) without downloading rows; also the expected row count of a records_list segment. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ffiec-cfpb%2Faggregations#inspect) |
| [`ffiec-cfpb/filers`](../models/ffiec-cfpb/filers.md) | Who the lenders in a segment are, and how many records each contributes; the LEIs feed the `lei` selector of records_list, source_status… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ffiec-cfpb%2Ffilers#inspect) |
| [`ffiec-cfpb/records-get`](../models/ffiec-cfpb/records-get.md) | Re-read a single row returned earlier. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ffiec-cfpb%2Frecords-get#inspect) |
| [`ffiec-cfpb/records-list`](../models/ffiec-cfpb/records-list.md) | The full current list for a segment. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ffiec-cfpb%2Frecords-list#inspect) |
| [`ffiec-cfpb/source-status`](../models/ffiec-cfpb/source-status.md) | Before records_list, to learn the publication id, the file size (pages = size / window) and the expected record count, or on a schedule to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ffiec-cfpb%2Fsource-status#inspect) |

## Quick start

[Preview `ffiec-cfpb/aggregations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ffiec-cfpb%2Faggregations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ffiec-cfpb/aggregations", "year": "2024"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
