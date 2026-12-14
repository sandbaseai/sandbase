# Firecrawl Trends Trending Now API: pricing, parameters and code examples

`firecrawl/trends-trending-now` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

What people are searching for right now in a country; news and breakout topics.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-trending-now"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-trending-now', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-trending-now", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-trending-now", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/firecrawl/trends-trending-now` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Two-letter country code. Pattern: ^[A-Z]{2}$.  |
| `hours` | number |  | Look-back window in hours (168 = 7 days).  |

## Details

This API returns search queries that are surging in popularity within a specified country over a look-back window of up to 7 days. Requests accept an optional two-letter country code and duration in hours. Each entry details estimated search volume, percentage growth, associated categories, and related search queries.

### Use cases

- Detecting breaking news and sudden real-time events emerging within a country.
- Identifying breakout search queries to inform timely content creation and social campaigns.
- Tracking sudden spikes in interest around sports matches, entertainment, or industry topics.
- Triggering automated alerts when high-velocity search queries match tracked keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-trending-now" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `geo` | string | No | Two-letter country code. Pattern: ^[A-Z]{2}$. |
| `hours` | number | No | Look-back window in hours (168 = 7 days). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "geo": "US",
  "hours": 24,
  "observed_at_ms": 1797128263115,
  "source_url": "https://trends.firecrawl.dev/trending?geo=US&hours=24",
  "trends": [
    {
      "active": true,
      "categories": [
        "Other"
      ],
      "ended_at": null,
      "explore_url": "https://trends.firecrawl.dev/explore?q=army+navy+game&geo=US&date=now+1-d",
      "increase_percent": 1000,
      "related_queries": [
        "army navy game"
      ],
      "search_volume": 1000000,
      "started_at": "2026-12-12T10:40:00Z",
      "term": "army navy game"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `geo` | The two-letter country code used to filter the trending search results. |
| `hours` | The look-back duration in hours applied to the search trend query. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the trend data snapshot was recorded. |
| `trends[].term` | The primary search term or topic identified as trending. |
| `trends[].search_volume` | The approximate total search count for the topic over the look-back window. |
| `trends[].increase_percent` | The percentage surge in search traffic relative to previous baseline activity. |
| `trends[].active` | A boolean indicating whether the search term is currently surging. |
| `trends[].started_at` | The ISO 8601 UTC timestamp marking when the search topic began surging. |
| `trends[].ended_at` | The ISO 8601 UTC timestamp marking when the surge ended, or null if still active. |
| `trends[].related_queries[]` | A list of related search phrases clustered under the primary trending term. |

### Notes

- The geo parameter requires a two-letter uppercase country code conforming to the pattern ^[A-Z]{2}$.
- Supported hours look-back values typically include 4, 24, 48, or 168 (representing 7 days).
- When a trend is ongoing, active will be true and ended_at will be null.
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-trending-now.json`](../../../catalog/models/firecrawl/trends-trending-now.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-trending-now
