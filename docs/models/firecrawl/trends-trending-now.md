# Firecrawl Trends Trends Trending Now API: pricing, parameters and code examples

`firecrawl/trends-trending-now` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

What people are searching for right now in a country; news and breakout topics.

## Pricing

- **$0.01 per call** (USD)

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

Trends 'Trending now': searches surging in a country over the past 4, 24 or 48 hours or 7 days, in 's order. Each trend has approximate search volume, percent increase, UTC start (and end once it is no longer active), 's category names, the related searches grouped into it, and an Explore link.

### When to use

What people are searching for right now in a country; news and breakout topics.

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

### Notes

- Data comes from Firecrawl Trends through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-trending-now.json`](../../../catalog/models/firecrawl/trends-trending-now.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-trending-now
