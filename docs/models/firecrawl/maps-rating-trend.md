# Firecrawl Maps Rating Trend API: pricing, parameters and code examples

`firecrawl/maps-rating-trend` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Monthly rating trend for one business from its newest 60 reviews (one request): per calendar month the review count, average rating and owner responses, plus the same summary as reviews.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/maps-rating-trend", "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/maps-rating-trend', {'feature_id': '0x808580f112dc711d:0xbfb3fcde3487fb40'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/maps-rating-trend", {
  "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/maps-rating-trend", sandbase.Params{
	"feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40",
})
```

Same call via the path form: `POST /v1/api/firecrawl/maps-rating-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `language` | string |  | Language for the fetched review sample (hl parameter), e.g. en, es, ru, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$.  |
| `feature_id` | string | yes | Maps feature id from search or a Maps place URL. Pattern: ^0x[0-9a-fA-F]{1,16}:0x[0-9a-fA-F]{1,16}$.  |

## Details

This API returns monthly rating trends and review statistics for a single place based on a sample of its 60 most recent reviews. It requires a Maps feature ID and optionally accepts a language code for localized review sampling.

### Use cases

- Track recent month-over-month customer satisfaction changes for a specific business location.
- Monitor how consistently a business responds to customer reviews over time.
- Analyze the recent star rating distribution and text review frequency for a competitor.
- Detect sudden drops or spikes in monthly review volume and ratings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/maps-rating-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `feature_id` | string | Yes | Maps feature id from search or a Maps place URL. Pattern: ^0x[0-9a-fA-F]{1,16}:0x[0-9a-fA-F]{1,16}$. |
| `language` | string | No | Language for the fetched review sample (hl parameter), e.g. en, es, ru, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "feature_id": "0x808580f112dc711d:0xbfb3fcde3487fb40",
  "months": [
    {
      "average_rating": 4.173913043478261,
      "month": "2026-12",
      "owner_responses": 44,
      "review_count": 46
    }
  ],
  "observed_at_ms": 1797128945119,
  "sample_oldest_published_at_ms": 1795613018460,
  "sample_size": 60,
  "source_url": "https://maps.firecrawl.dev/place/0x808580f112dc711d%3A0xbfb3fcde3487fb40",
  "summary": {
    "owner_response_rate": 0.9666666666666667,
    "owner_responses": 58,
    "sample_average_rating": 4.15,
    "sample_histogram": {
      "1": 4,
      "2": 3,
      "3": 9,
      "4": 8,
      "5": 36
    },
    "sample_size": 60,
    "with_text": 41
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `feature_id` | The unique Maps identifier string for the queried place in hexadecimal format. |
| `months[].month` | The calendar month of the aggregated reviews formatted as YYYY-MM in UTC. |
| `months[].average_rating` | The mean star rating for all reviews published within that calendar month. |
| `months[].review_count` | The total number of reviews published during that calendar month in the sample. |
| `months[].owner_responses` | The number of reviews from that month that received a merchant response. |
| `sample_size` | The total count of reviews included in the analysis, capped at 60. |
| `sample_oldest_published_at_ms` | The publication timestamp of the oldest review included in the sample, in Unix milliseconds. |
| `summary.owner_response_rate` | The ratio of reviewed entries that received an owner reply across the full sample, from 0.0 to 1.0. |
| `summary.sample_histogram` | An object containing the counts of reviews broken down by star rating from 1 to 5. |
| `summary.with_text` | The count of reviews in the sample that included written text alongside the rating. |

### Notes

- Metrics are strictly computed from a fixed sample of up to 60 of the newest reviews; older historical data beyond this cutoff is not included.
- Monthly buckets are aligned to UTC calendar months.
- Data comes from Firecrawl Maps and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/maps-rating-trend.json`](../../../catalog/models/firecrawl/maps-rating-trend.json) · Store page: https://www.sandbase.ai/model/firecrawl/maps-rating-trend
