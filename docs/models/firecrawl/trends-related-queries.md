# Firecrawl Trends Trends Related Queries API: pricing, parameters and code examples

`firecrawl/trends-related-queries` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Keyword research: what else people search alongside a term, and what is newly rising.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-related-queries", "keyword": "pizza"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-related-queries', {'keyword': 'pizza'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-related-queries", {
  "keyword": "pizza"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-related-queries", sandbase.Params{
	"keyword": "pizza",
})
```

Same call via the path form: `POST /v1/api/firecrawl/trends-related-queries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$.  |
| `time` | string |  | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or…  |
| `keyword` | string | yes | One search term or topic id from suggestions; no commas.  |
| `category` | number |  | Trends category id; 0 is all categories.  |
| `property` | string |  | Which search to measure: web, images, news, youtube or shopping.  |

## Details

Related searches for one term or topic (Trends Explore 'Related queries'): top queries ranked by relative popularity (0-100, not absolute search counts) and rising queries ranked by growth versus the previous period (percent, or Breakout above 5000%). Each has a Trends Explore link. Lists are 's, unfiltered and in 's order: they come from other searches by the same searchers, not from semantic similarity, and rising lists can be led by unrelated queries exactly as on 's Explore page; check relevance before relying on them. For low-volume terms returns empty lists: each empty list gets an insufficient_search_volume warning scoped to /top or /rising, and data_status is insufficient_volume when both are empty. That means too little search volume, not zero demand.

### When to use

Keyword research: what else people search alongside a term, and what is newly rising.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-related-queries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "pizza"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | number | No | Trends category id; 0 is all categories. |
| `geo` | string | No | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$. |
| `keyword` | string | Yes | One search term or topic id from suggestions; no commas. |
| `property` | string | No | Which search to measure: web, images, news, youtube or shopping. |
| `time` | string | No | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or month. Pattern: ^(now 1-H/now 4-H/now 1-d/now 7-d/today 1-m/today 3-m/today 12-m/today 5-y/all/[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{4}-[0-9]{2}-[0-9]{2})$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": 0,
  "data_status": "ok",
  "geo": "",
  "keyword": "pizza",
  "observed_at_ms": 1797128262270,
  "property": "web",
  "rising": [
    {
      "breakout": true,
      "explore_url": "https://trends.firecrawl.dev/explore?q=best+hiking+boots&date=today+12-m",
      "formatted_value": "Breakout",
      "query": "best hiking boots",
      "value": 5700
    }
  ],
  "source_url": "https://trends.firecrawl.dev/explore?q=pizza&date=today+12-m",
  "time": "today 12-m",
  "top": [
    {
      "explore_url": "https://trends.firecrawl.dev/explore?q=pizza+near+me&date=today+12-m",
      "formatted_value": "100",
      "query": "pizza near me",
      "value": 100
    }
  ],
  "warnings": []
}
```

### Notes

- Data comes from Firecrawl Trends through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-related-queries.json`](../../../catalog/models/firecrawl/trends-related-queries.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-related-queries
