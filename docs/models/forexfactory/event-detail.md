# Forex Factory Event Detail API: pricing, parameters and code examples

`forexfactory/event-detail` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After list_events gave an event_id; for the full history use event_history (paged) or event_graph (numeric series).

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a4631e0eb65427ae731f134e072afd18e4c2e8949a848e66bbc39bf6ee65181f",
      "capability": "economic-calendar/event_detail",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a0A3bDLHi42",
      "feedbackToken": "v1.WyJhNDYzMWUwZWI2NTQyN2FlNzMxZjEzNGUwNzJhZmQxOGU0YzJlODk0OWE4NDhlNjZiYmMzOWJmNmVlNjUxODFmIiwiZm9yZXhmYWN0b3J5LWNvbSIsImVjb25vbWljLWNhbGVuZGFyL2V2ZW50X2RldG...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "forexfactory-com",
      "providerRequestId": "bb6c34b0-bae7-4526-b855-12503ef178dc",
      "workflowRunId": "bb6c34b0-bae7-4526-b855-12503ef178dc"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Forex Factory through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-detail.json`](../../../catalog/models/forexfactory/event-detail.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-detail
