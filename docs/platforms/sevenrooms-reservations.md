# SevenRooms reservations API: 1 endpoints with pricing and code examples

Call 1 SevenRooms reservations endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sevenrooms/venue`](../models/sevenrooms/venue.md) | Look up public venue identity, address, phone and IANA timezone by known venue URL key. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sevenrooms%2Fvenue#inspect) |

## Quick start

[Preview `sevenrooms/venue` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sevenrooms%2Fvenue) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sevenrooms/venue", "venue": "bennelong"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
