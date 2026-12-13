# Forex Factory Event History API: pricing, parameters and code examples

`forexfactory/event-history` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To read an indicator's release history further back than the five rows event_detail returns; event_graph gives the same values as numbers for charting.

## Pricing

- **$0.01 per call** (USD)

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

The Forex Factory Event History API returns the historical release log for a macroeconomic indicator, ordered newest first. It requires an `event_id` representing any release of the indicator and accepts an optional `depth` parameter to control pagination. Each row provides the release date, actual figure, forecast, previous value, revision notes, and better/worse evaluation.

### Use cases

- Retrieve historical releases beyond the five most recent entries provided by the standard detail endpoint.
- Track macroeconomic forecasting accuracy by comparing historical forecasts against actual outcomes.
- Analyze sequential revisions to past indicator readings over extended historical periods.
- Evaluate historical economic performance trends categorized as better or worse than market expectations.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "1de1ae057dfe1cea59cc999cafeb0bc9a90954d5e57e326500d58e0a16caff03",
      "capability": "economic-calendar/event_history",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "aDrQ8-ufWA5",
      "feedbackToken": "v1.WyIxZGUxYWUwNTdkZmUxY2VhNTljYzk5OWNhZmViMGJjOWE5MDk1NGQ1ZTU3ZTMyNjUwMGQ1OGUwYTE2Y2FmZjAzIiwiZm9yZXhmYWN0b3J5LWNvbSIsImVjb25vbWljLWNhbGVuZGFyL2V2ZW50X2hpc3...",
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
      "providerRequestId": "febe027f-6ed9-4fb4-b4f3-c4bc9eb341a5",
      "workflowRunId": "febe027f-6ed9-4fb4-b4f3-c4bc9eb341a5"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List containing execution metadata, provider run status, and response details for the requested event history query. |
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record as a hexadecimal string. |
| `alexandria[].capability` | The specific capability invoked for the request, such as 'economic-calendar/event_history'. |
| `alexandria[].error` | Error object populated when the requested resource or event ID cannot be found or processed. |
| `alexandria[].error.code` | Machine-readable error classification string, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable description explaining the cause of the query failure. |
| `alexandria[].error.status` | HTTP-style status code representing the outcome of the underlying operation, such as 404. |
| `alexandria[].provider` | The identifier of the underlying data source provider, such as 'forexfactory-com'. |
| `alexandria[].providerRequestId` | Unique request identifier string assigned by the provider run. |

### Notes

- Obtain an initial `event_id` from [forexfactory/list-events](/apis/forexfactory/list-events) or [forexfactory/event-detail](/apis/forexfactory/event-detail).
- Pagination is cumulative via the `depth` parameter: depth 1 returns approximately 15 rows, depth 2 returns 35, and depth 3 returns 65, with each step returning a longer prefix that supersedes the previous response.
- Check the `has_more` field in successful responses to verify if a deeper `next_depth` value is available.
- To access these same historical values structured as numerical series for charting, use [forexfactory/event-graph](/apis/forexfactory/event-graph).
- Data comes from Forex Factory and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/event-history.json`](../../../catalog/models/forexfactory/event-history.json) · Store page: https://www.sandbase.ai/model/forexfactory/event-history
