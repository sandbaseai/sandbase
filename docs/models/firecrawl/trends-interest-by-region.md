# Firecrawl Trends Interest by Region API: pricing, parameters and code examples

`firecrawl/trends-interest-by-region` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Where a term is most popular: top states, countries, metros or cities.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/trends-interest-by-region", "keywords": ["[]"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/trends-interest-by-region', {'keywords': ['[]']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/trends-interest-by-region", {
  "keywords": [
    "[]"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/trends-interest-by-region", sandbase.Params{
	"keywords": []any{"[]"},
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

This API returns relative search interest broken down by geographic areas such as countries, subregions, metros, or cities for up to five terms or topics. It requires a list of keywords and accepts optional filters for geographical scope, breakdown resolution, search property, category, and time range. Results reflect search share on a relative 0 to 100 scale rather than absolute search volumes.

### Use cases

- Compare relative brand awareness across different US states or Nielsen DMAs.
- Identify countries showing the highest relative search interest for an export product.
- Determine which metro areas generate the strongest interest for competing keyword topics.
- Analyze localized geographic demand across distinct search properties like YouTube, News, or Shopping.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/trends-interest-by-region" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["[]"]}'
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
  "alexandria": [
    {
      "alexandriaId": "ab4ca8231bfc0e8799a83c22fbbcfcd66ceba6d95d1e85e294c0beb81f5e1cb2",
      "capability": "trends/interest_by_region",
      "error": {
        "code": "provider_error",
        "message": "The data source changed what it returns, and this provider can no longer read it. Retrying will not help until the provider is updated. Nothing was charged.",
        "status": 502
      },
      "feedbackRef": "aEZIAFQ01rp",
      "feedbackToken": "v1.WyJhYjRjYTgyMzFiZmMwZTg3OTlhODNjMjJmYmJjZmNkNjZjZWJhNmQ5NWQxZTg1ZTI5NGMwYmViODFmNWUxY2IyIiwiZmlyZWNyYXdsLXRyZW5kcyIsInRyZW5kcy9pbnRlcmVzdF9ieV9yZWdpb24iLD...",
      "provider": "firecrawl-trends",
      "providerRequestId": "20ecf9b0-9e0f-4fe3-82c0-24cfdeaf9cb0",
      "workflowRunId": "20ecf9b0-9e0f-4fe3-82c0-24cfdeaf9cb0"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of capability execution items returned by the platform for the request. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier string for the execution record. |
| `alexandria[].capability` | The specific capability invoked, set to trends/interest_by_region. |
| `alexandria[].error.code` | Machine-readable error category string, such as provider_error. |
| `alexandria[].error.message` | Text description explaining why the request failed or could not be processed. |
| `alexandria[].error.status` | HTTP status code integer representing the error state, such as 502. |
| `alexandria[].providerRequestId` | UUID string assigned by the provider to track the specific downstream execution. |

### Notes

- The keywords array accepts between 1 and 5 terms or topic IDs evaluated against each other on a single relative scale.
- Valid resolution options depend strictly on geo: country is only valid for worldwide, metro applies only to the US and US states, and city is available across all regions.
- When a requested resolution has no data, the API automatically falls back to the next coarser level (such as city to metro, or metro to region).
- Data comes from Firecrawl Trends and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/trends-interest-by-region.json`](../../../catalog/models/firecrawl/trends-interest-by-region.json) · Store page: https://www.sandbase.ai/model/firecrawl/trends-interest-by-region
