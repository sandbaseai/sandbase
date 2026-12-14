# Forex Factory Event History API: pricing, parameters and code examples

`forexfactory/event-history` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the same values as numbers for charting.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-history", "event_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/event-history', {'event_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/event-history", {
  "event_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/event-history", sandbase.Params{
	"event_id": 10,
})
```

Same call via the path form: `POST /v1/api/forexfactory/event-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `depth` | number |  | Show More step, cumulative: depth 1 is the first expansion (about 15 newest releases), each further step returns a longer prefix. Pass next_depth from the previous response to go deeper.  |
| `event_id` | number | yes | Any release event id of the indicator (from list_events).  |

## Details

An indicator's release history (newest first) keyed by any of its release event ids: date, actual, forecast, previous, revision and the site's better/worse judgement. `depth` is the site's Show More step and is cumulative: each step returns a longer prefix of the same history (observed 15 rows at depth 1, 35 at 2, 65 at 3), so one call at the returned continuation depth supersedes the previous one; `has_more` says whether a deeper step exists.

### When to use

To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the same values as numbers for charting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/event-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `depth` | number | No | Show More step, cumulative: depth 1 is the first expansion (about 15 newest releases), each further step returns a longer prefix. Pass next_depth from the previous response to go deeper. |
| `event_id` | number | Yes | Any release event id of the indicator (from list_events). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "depth": 1,
  "event_count": 15,
  "event_id": 148235,
  "events": [
    {
      "actual": "0.2%",
      "actual_better_worse": null,
      "date": "Aug 26, 2026",
      "event_id": 148234,
      "forecast": "0.2%",
      "impact": "high",
      "previous": "0.1%",
      "revision": null,
      "revision_better_worse": null,
      "url": "https://www.forexfactory.com/calendar?day=aug26.2026#detail=148234"
    }
  ],
  "has_data_values": true,
  "has_more": true,
  "next_depth": 2,
  "observed_at_ms": 1791018187423,
  "source_url": "https://www.forexfactory.com/calendar/history/1-148235?i=1"
}
```

### Notes

- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-history.json`](../../../catalog/models/forexfactory/event-history.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-history
