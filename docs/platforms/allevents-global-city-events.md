# AllEvents Global City Events API: 2 endpoints with pricing and code examples

Call 2 AllEvents Global City Events endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`allevents-in/get-event`](../models/allevents-in/get-event.md) | Fetching complete metadata, venue location, description, and ticket details for an AllEvents event URL returned by list_city_events. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=allevents-in%2Fget-event#inspect) |
| [`allevents-in/list-city-events`](../models/allevents-in/list-city-events.md) | Discovering upcoming concerts, conferences, workshops, festivals, and local events in any city listed on AllEvents. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=allevents-in%2Flist-city-events#inspect) |

## Quick start

[Preview `allevents-in/get-event` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=allevents-in%2Fget-event) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "allevents-in/get-event", "url": "https://allevents.in/london/jesus-christ-superstar/300042736470"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
