# Particle Rankings Show Summary API: pricing, parameters and code examples

`particle/rankings-show-summary` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for how big a show is on the charts in one call: its best rank and how widely it charts.

## Pricing

- **$0.05 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-show-summary", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-show-summary', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-show-summary", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-show-summary", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/rankings-show-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

The Particle Rankings Show Summary endpoint returns an aggregated summary of a podcast's chart presence across platforms, categories, and countries, including its best rank. It requires a show identifier passed in the request body, such as an official podcast slug, a Particle ID, or an Apple collection ID. When successful, it condenses broad charting metrics into a single record.

### Use cases

- Evaluate the overall chart reach and performance of a podcast across multiple ranking platforms in a single call.
- Determine the highest chart position a podcast has reached across all tracked charts.
- Measure how widely a show charts by comparing counts of distinct categories and countries.
- Quickly qualify potential podcast advertising targets based on their peak chart placements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-show-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "dbfce4642a276979c89e6bdc90058df424f31cf5bf486225c9054c21b297061b",
      "capability": "rankings/show/summary",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aR0I_cUoKi6",
      "feedbackToken": "v1.WyJkYmZjZTQ2NDJhMjc2OTc5Yzg5ZTZiZGM5MDA1OGRmNDI0ZjMxY2Y1YmY0ODYyMjVjOTA1NGMyMWIyOTcwNjFiIiwicGFydGljbGUiLCJyYW5raW5ncy9zaG93L3N1bW1hcnkiLDE3OTcxODA5NzBd.V...",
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
      "provider": "particle",
      "providerRequestId": "acfd77d7-dacf-45bc-85c3-ec4413d6f005"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier for the execution of this capability. |
| `alexandria[].capability` | The capability name executed, such as rankings/show/summary. |
| `alexandria[].error.code` | Machine-readable error classification string returned when a record cannot be found. |
| `alexandria[].error.message` | Human-readable description explaining why the request failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 404. |
| `alexandria[].provider` | The data provider that handled the request, here set to particle. |
| `alexandria[].providerRequestId` | Provider-specific request tracking UUID. |

### Notes

- The id field accepts an official podcast slug, a Particle ID, or a numeric Apple collection ID; manually constructed slugs return a 404 error.
- Valid podcast identifiers and slugs can be discovered using [particle/podcasts-search](/apis/particle/podcasts-search).
- To view historical ranking trajectories instead of an aggregated summary, use [particle/rankings-show-history](/apis/particle/rankings-show-history).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-show-summary.json`](../../../catalog/models/particle/rankings-show-summary.json) · Store page: https://www.sandbase.ai/model/particle/rankings-show-summary
