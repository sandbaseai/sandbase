# Forex Factory API: 5 endpoints with pricing and code examples

Call 5 Forex Factory endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`forexfactory/event-detail`](../models/forexfactory/event-detail.md) | After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forexfactory%2Fevent-detail#inspect) |
| [`forexfactory/event-graph`](../models/forexfactory/event-graph.md) | For charting or computing over an indicator's history; event_history gives the same releases as paged strings with links. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forexfactory%2Fevent-graph#inspect) |
| [`forexfactory/event-history`](../models/forexfactory/event-history.md) | To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the same values as numbers… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forexfactory%2Fevent-history#inspect) |
| [`forexfactory/list-events`](../models/forexfactory/list-events.md) | To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail, event_history or event_graph. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forexfactory%2Flist-events#inspect) |
| [`forexfactory/search-events`](../models/forexfactory/search-events.md) | Search Forex Factory indicators by name fragment with a text query. Retrieve matching series identifiers, slugs, impact levels, and page… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forexfactory%2Fsearch-events#inspect) |

## Quick start

[Preview `forexfactory/event-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=forexfactory%2Fevent-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-detail", "event_id": 149362}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
