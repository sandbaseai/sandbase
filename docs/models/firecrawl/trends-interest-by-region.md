# Firecrawl Trends Interest by Region API: pricing, parameters and code examples

`firecrawl/trends-interest-by-region` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Where a term is most popular: top states, countries, metros or cities.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-interest-by-region", "keywords": ["pizza"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-interest-by-region', {'keywords': ['pizza']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-interest-by-region", {
  "keywords": [
    "pizza"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-interest-by-region", sandbase.Params{
	"keywords": []any{"pizza"},
})
```

Same call via the path form: `POST /v1/api/firecrawl/trends-interest-by-region` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | string |  | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$.  |
| `time` | string |  | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or…  |
| `category` | number |  | Trends category id; 0 is all categories.  |
| `keywords` | array | yes | 1 to 5 search terms or topic ids, compared on one relative 0-100 scale.  |
| `property` | string |  | Which search to measure: web, images, news, youtube or shopping.  |
| `resolution` | string |  | Breakdown level; defaults to 's for the geo. country: worldwide only. region: inside a country. metro: US Nielsen DMA (US or a US state). city: anywhere (the only option inside a US metro or a non-US region). Falls…  |

## Details

Search interest by location for 1-5 terms or topics (Trends Explore 'Interest by subregion'). With one keyword values are 0-100 relative to the top location (share of that location's searches, so a small place can outrank a large one); with several, each keyword's percentage share of the location's searches. Values are relative, not absolute search counts. Resolutions offers by geo: worldwide: country (default), metro, city; US: region (default), metro (Nielsen DMA), city; another country: region (default), city (metro is a US breakdown and lists no locations in e.g. DE or LT, so requesting it there is invalid_input); a US state: metro (default), city; a US metro or a non-US region: city only. An unsupported combination is invalid_input at /resolution. Locations without data for any keyword are omitted, as on 's page. When the requested (or default) breakdown has no location with data, the next coarser one is tried: city, then metro, then region in the US; city, then region in other countries; city or metro, then country worldwide; city, then metro in a US state. `resolution` is the breakdown returned, `requested_resolution` the one asked for, and a warning such as city_resolution_unavailable_fallback_metro says so. If no breakdown has data, `regions` is empty with data_status insufficient_volume and an insufficient_search_volume warning: has too little search volume, which is not zero demand. City breakdowns list 's own sample of about 200 places, and for many terms outside the largest markets none of them has data.

### When to use

Where a term is most popular: top states, countries, metros or cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-interest-by-region" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["pizza"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | number | No | Trends category id; 0 is all categories. |
| `geo` | string | No | Location: empty for worldwide, an ISO country (US), region (US-CA) or US metro (US-CA-807). Pattern: ^([A-Z]{2}(-[A-Z0-9]{1,3}(-[0-9]{3})?)?)?$. |
| `keywords` | array<string> | Yes | 1 to 5 search terms or topic ids, compared on one relative 0-100 scale. |
| `property` | string | No | Which search to measure: web, images, news, youtube or shopping. |
| `resolution` | string | No | Breakdown level; defaults to 's for the geo. country: worldwide only. region: inside a country. metro: US Nielsen DMA (US or a US state). city: anywhere (the only option inside a US metro or a non-US region). Falls back to a coarser level when the requested one has no data. |
| `time` | string | No | Time range: now 1-H, now 4-H, now 1-d, now 7-d, today 1-m, today 3-m, today 12-m, today 5-y, all, or `YYYY-MM-DD YYYY-MM-DD` (from 2004-01-01). Shorter ranges give finer buckets (minute, hour, day); longer ones week or month. Pattern: ^(now 1-H/now 4-H/now 1-d/now 7-d/today 1-m/today 3-m/today 12-m/today 5-y/all/[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{4}-[0-9]{2}-[0-9]{2})$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": 0,
  "data_status": "ok",
  "geo": "",
  "keywords": [
    "pizza"
  ],
  "observed_at_ms": 1797239254984,
  "property": "web",
  "regions": [
    {
      "geo_code": "PR",
      "geo_name": "Puerto Rico",
      "has_data": [
        true
      ],
      "values": [
        100
      ]
    }
  ],
  "requested_resolution": "country",
  "resolution": "country",
  "source_url": "https://trends.firecrawl.dev/explore?q=pizza&date=today+12-m",
  "time": "today 12-m",
  "warnings": []
}
```

### Notes

- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-interest-by-region.json`](../../../catalog/models/firecrawl/trends-interest-by-region.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-interest-by-region
