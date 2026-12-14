# Forex Factory Event Detail API: pricing, parameters and code examples

`forexfactory/event-detail` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-detail", "event_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/event-detail', {'event_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/event-detail", {
  "event_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/event-detail", sandbase.Params{
	"event_id": 10,
})
```

Same call via the path form: `POST /v1/api/forexfactory/event-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event_id` | number | yes | Per-release event id from list_events (e.g. 148235).  |

## Details

Details of one calendar release: the site's spec rows (Source, Measures, Usual Effect, Frequency, Next Release, FF Notes, Why Traders Care, Acro Expand) and the first page of the indicator's release history with actual, forecast, previous and revision values.

### When to use

After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/event-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | number | Yes | Per-release event id from list_events (e.g. 148235). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "event_id": 148235,
  "history": {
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
    "has_more": true
  },
  "linked_thread_count": 0,
  "next_release": {
    "date": "Oct 29, 2026",
    "event_id": 148236
  },
  "observed_at_ms": 1791018179422,
  "source_url": "https://www.forexfactory.com/calendar/details/1-148235",
  "specs": [
    {
      "html": "<a rel=\"nofollow noopener\" target=\"_blank\" href=\"https://www.bea.gov/\">Bureau of Economic Analysis</a> (<a rel=\"nofollow noopener\" target=\"_blank\" href=\"http...",
      "text": "Bureau of Economic Analysis (latest release)",
      "title": "Source"
    }
  ]
}
```

### Notes

- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-detail.json`](../../../catalog/models/forexfactory/event-detail.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-detail
