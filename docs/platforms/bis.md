# BIS API: 5 endpoints with pricing and code examples

Call 5 BIS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-bis/dataflows-list`](../models/data-bis/dataflows-list.md) | Start here to discover dataflow ids and bulk file URLs; every other function takes a dataflow id from this list. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-bis%2Fdataflows-list#inspect) |
| [`data-bis/records-get`](../models/data-bis/records-get.md) | Look up one series such as Q.US.R.628 in WS_SPP, or one observation by its record id bis:<dataflow>:<series key>:<TIME_PERIOD>. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-bis%2Frecords-get#inspect) |
| [`data-bis/records-list`](../models/data-bis/records-list.md) | Full collection of a dataflow (WS_SPP, WS_DPP, WS_CPP, ...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-bis%2Frecords-list#inspect) |
| [`data-bis/search`](../models/data-bis/search.md) | Find series keys by words ('commercial property prices Switzerland') or browse a topic's series (query '*' with topic CPP). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-bis%2Fsearch#inspect) |
| [`data-bis/source-status`](../models/data-bis/source-status.md) | Before a records_list crawl, or to answer 'has WS_CPP changed since my last pull?': compare content_sha256 with the one you stored. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-bis%2Fsource-status#inspect) |

## Quick start

[Preview `data-bis/dataflows-list` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-bis%2Fdataflows-list) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-bis/dataflows-list"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
