# MobilityData Mobility Database API: 5 endpoints with pricing and code examples

Call 5 MobilityData Mobility Database endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mobilitydatabase/feeds-search`](../models/mobilitydatabase/feeds-search.md) | Find the feed ids for an area or an agency before calling source_status, records_list or records_changes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mobilitydatabase%2Ffeeds-search#inspect) |
| [`mobilitydatabase/records-changes`](../models/mobilitydatabase/records-changes.md) | List the dataset versions MobilityData mirrored since a given date to decide which publications to collect. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mobilitydatabase%2Frecords-changes#inspect) |
| [`mobilitydatabase/records-get`](../models/mobilitydatabase/records-get.md) | Fetch one stop, route, trip or calendar entry when its id is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mobilitydatabase%2Frecords-get#inspect) |
| [`mobilitydatabase/records-list`](../models/mobilitydatabase/records-list.md) | Collect stops, routes, trips, stop_times, shapes or calendars for a feed found with feeds_search; follow next_cursor until null. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mobilitydatabase%2Frecords-list#inspect) |
| [`mobilitydatabase/source-status`](../models/mobilitydatabase/source-status.md) | Decide whether a feed has a new dataset since the last collection, and whether records_list can read it or must hand the producer URL off. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mobilitydatabase%2Fsource-status#inspect) |

## Quick start

[Preview `mobilitydatabase/feeds-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mobilitydatabase%2Ffeeds-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mobilitydatabase/feeds-search"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
