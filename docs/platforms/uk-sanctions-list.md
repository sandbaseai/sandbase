# UK Sanctions List API: 4 endpoints with pricing and code examples

Call 4 UK Sanctions List endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sanctionslist-fcdo-gov-uk/records-changes`](../models/sanctionslist-fcdo-gov-uk/records-changes.md) | Incremental refresh after a known date; pair it with a snapshot diff for delistings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sanctionslist-fcdo-gov-uk%2Frecords-changes#inspect) |
| [`sanctionslist-fcdo-gov-uk/records-get`](../models/sanctionslist-fcdo-gov-uk/records-get.md) | Fetch or refresh one record whose UniqueID (source_record_id) is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sanctionslist-fcdo-gov-uk%2Frecords-get#inspect) |
| [`sanctionslist-fcdo-gov-uk/records-list`](../models/sanctionslist-fcdo-gov-uk/records-list.md) | Full-list collection into a downstream table; one page at a time, never pages in parallel (the host's AWS WAF rate rule is about 10… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sanctionslist-fcdo-gov-uk%2Frecords-list#inspect) |
| [`sanctionslist-fcdo-gov-uk/source-status`](../models/sanctionslist-fcdo-gov-uk/source-status.md) | Before a collection run, to decide whether the list changed since the last publication_id, or to get the file URLs and size for a hand-off. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sanctionslist-fcdo-gov-uk%2Fsource-status#inspect) |

## Quick start

[Preview `sanctionslist-fcdo-gov-uk/records-changes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sanctionslist-fcdo-gov-uk%2Frecords-changes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sanctionslist-fcdo-gov-uk/records-changes", "since": "2026-10-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
