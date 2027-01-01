# GO Tracker API: 6 endpoints with pricing and code examples

Call 6 GO Tracker endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gotracker-ca/lines`](../models/gotracker-ca/lines.md) | Look up station and line codes for the other functions, list the stations on a line, or map a trip number to its line. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gotracker-ca%2Flines#inspect) |
| [`gotracker-ca/station-alerts`](../models/gotracker-ca/station-alerts.md) | Are there service changes or notices affecting a GO station. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gotracker-ca%2Fstation-alerts#inspect) |
| [`gotracker-ca/station-departures`](../models/gotracker-ca/station-departures.md) | When is the next GO train from a station, is it late, and which track. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gotracker-ca%2Fstation-departures#inspect) |
| [`gotracker-ca/train-positions`](../models/gotracker-ca/train-positions.md) | Where is my GO train now, how late are trains on a line, or which trains are running. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gotracker-ca%2Ftrain-positions#inspect) |
| [`gotracker-ca/trip-detail`](../models/gotracker-ca/trip-detail.md) | How late is trip 1620 at each stop, or when did a train reach a station. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gotracker-ca%2Ftrip-detail#inspect) |
| [`gotracker-ca/union-departures`](../models/gotracker-ca/union-departures.md) | Which platform is my GO train at Union, or what leaves Union next on a line. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gotracker-ca%2Funion-departures#inspect) |

## Quick start

[Preview `gotracker-ca/lines` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gotracker-ca%2Flines) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gotracker-ca/lines"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
