# Forex Factory API: 5 endpoints with pricing and code examples

Call 5 Forex Factory endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`forexfactory/event-detail`](../models/forexfactory/event-detail.md) | After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series). | about $0.01 per call |
| [`forexfactory/event-graph`](../models/forexfactory/event-graph.md) | For charting or computing over an indicator's history; event_history gives the same releases as paged strings with links. | about $0.01 per call |
| [`forexfactory/event-history`](../models/forexfactory/event-history.md) | To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the same values as numbers… | about $0.01 per call |
| [`forexfactory/list-events`](../models/forexfactory/list-events.md) | To see what is scheduled or was released in a date window, or to find an event_id to pass to event_detail, event_history or event_graph. | about $0.01 per call |
| [`forexfactory/search-events`](../models/forexfactory/search-events.md) | To find an indicator series (e.g. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-detail", "event_id": 149362}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
