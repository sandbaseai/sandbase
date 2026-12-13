# Forex Factory Event Graph API: pricing, parameters and code examples

`forexfactory/event-graph` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

For charting or computing over an indicator's history; event_history gives the same releases as paged strings with links.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/event-graph", "event_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/event-graph', {'event_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/event-graph", {
  "event_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/event-graph", sandbase.Params{
	"event_id": 10,
})
```

Same call via the path form: `POST /v1/api/forexfactory/event-graph` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Most recent points to return (the site's chart asks for 100).  |
| `event_id` | number | yes | Any release event id of the indicator (from list_events).  |

## Details

Numeric history series of an indicator (the data behind the site's event chart): per release the actual, forecast and revision as numbers and as formatted strings, the period label and epoch time, oldest first.

### When to use

For charting or computing over an indicator's history; event_history gives the same releases as paged strings with links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/event-graph" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | number | Yes | Any release event id of the indicator (from list_events). |
| `limit` | number | No | Most recent points to return (the site's chart asks for 100). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "caff3a5c221e691d381dbac9d51cd586844c8d927d1d712e190cbc88d089c4c7",
      "capability": "economic-calendar/event_graph",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "azQ_PBemMSJ",
      "feedbackToken": "v1.WyJjYWZmM2E1YzIyMWU2OTFkMzgxZGJhYzlkNTFjZDU4Njg0NGM4ZDkyN2QxZDcxMmUxOTBjYmM4OGQwODljNGM3IiwiZm9yZXhmYWN0b3J5LWNvbSIsImVjb25vbWljLWNhbGVuZGFyL2V2ZW50X2dyYX...",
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
      "providerRequestId": "4f5f5537-c634-4545-805a-23b259af4c84",
      "workflowRunId": "4f5f5537-c634-4545-805a-23b259af4c84"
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
Machine-readable: [`catalog/models/forexfactory/event-graph.json`](../../../catalog/models/forexfactory/event-graph.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-graph
