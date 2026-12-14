# BBB Search API: pricing, parameters and code examples

`bbb/search` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Find BBB business profiles by business name or category near a place (US or Canada).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/search", "query": "roofing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/search', {'query': 'roofing'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/search", {
  "query": "roofing"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/search", sandbase.Params{
	"query": "roofing",
})
```

Same call via the path form: `POST /v1/api/bbb/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Results page, 1 to 50 (15 results per page).  |
| `sort` | string |  | Result order.  |
| `query` | string | yes | Business name or category, 1 to 200 characters, e.g. roofing, Comcast, moving company.  |
| `country` | string |  | Which BBB site to search.  |
| `location` | string |  | City and state/province (Austin, TX) or postal code, up to 120 characters. Omit for a nationwide search.  |

## Details

Find BBB business profiles by business name or category near a place (US or Canada). Returns one page of 15 results with each business's BBB letter grade, accreditation flag, categories, address, phones, coordinates and profile URL, plus totals for pagination. BBB's matching is fuzzy: check the returned name.

### When to use

Find BBB business profiles by business name or category near a place (US or Canada). Returns one page of 15 results with each business's BBB letter grade, accreditation flag, categories, address, phones, coordinates and profile URL, plus totals for pagination. BBB's matching is fuzzy: check the returned name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "roofing"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Business name or category, 1 to 200 characters, e.g. roofing, Comcast, moving company. |
| `location` | string | No | City and state/province (Austin, TX) or postal code, up to 120 characters. Omit for a nationwide search. |
| `country` | string | No | Which BBB site to search. |
| `page` | number | No | Results page, 1 to 50 (15 results per page). |
| `sort` | string | No | Result order. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "id": "<id>",
      "business_id": "<business_id>",
      "bbb_id": "<bbb_id>",
      "bbb_name": "<bbb_name>",
      "name": "<name>",
      "primary_category": "<primary_category>",
      "categories": [],
      "rating": "<rating>",
      "rating_score": 0,
      "accredited": false,
      "is_charity": false,
      "address": "<address>",
      "city": "<city>",
      "state": "<state>",
      "postal_code": "<postal_code>",
      "phones": [],
      "latitude": 0,
      "longitude": 0,
      "distance": 0,
      "profile_url": "<profile_url>",
      "local_report_url": "<local_report_url>",
      "logo_url": "<logo_url>",
      "out_of_business_status": "<out_of_business_status>",
      "service_areas_summary": []
    }
  ]
}
```

### Notes

- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/search.json`](../../../catalog/models/bbb/search.json) · Store page: https://www.sandbase.ai/model/bbb/search
