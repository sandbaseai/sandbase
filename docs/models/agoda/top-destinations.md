# Agoda Top Destinations API: pricing, parameters and code examples

`agoda/top-destinations` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover city ids to search without a free-text query.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/top-destinations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/top-destinations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/top-destinations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/top-destinations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/agoda/top-destinations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `scope` | string |  | Scope.  |
| `origin` | string |  | Traveller origin country (ISO 3166-1 alpha-2). Pattern: ^[A-Za-z]{2}$.  |

## Details

This API returns the most popular travel destination cities for users from a designated origin country. It supplies city IDs, property inventory counts, and landing page URLs for either international or domestic scopes. Requests accept optional parameters for the traveler origin country code, scope, and result limit.

### Use cases

- Populating homepage recommendation carousels based on a visitor's country.
- Analyzing property availability counts across major international travel hubs.
- Building dynamic destination guides targeted to specific traveler markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/top-destinations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `origin` | string | No | Traveller origin country (ISO 3166-1 alpha-2). Pattern: ^[A-Za-z]{2}$. |
| `scope` | string | No | Scope. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "destinations": [
    {
      "city_id": 14524,
      "country": "Malaysia",
      "country_id": 198,
      "image_url": "https://pix6.agoda.net/geo/city/14524/0435b08918aeb5e6ba2c933def5a3b57.jpg?ce=0&s=396x298&ar=4x3",
      "name": "Kuala Lumpur",
      "name_english": "Kuala Lumpur",
      "property_count": 19902,
      "url": "https://www.agoda.com/city/kuala-lumpur-my.html"
    }
  ],
  "header": "Most popular destinations",
  "observed_at_ms": 1797150515858,
  "origin": "US",
  "origin_country": "United States",
  "scope": "international",
  "source_url": "https://www.agoda.com/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `destinations[].city_id` | Unique numeric identifier for the destination city. |
| `destinations[].name` | Display name of the city. |
| `destinations[].country_id` | Unique numeric identifier for the country. |
| `destinations[].property_count` | Total count of properties listed on Agoda for the destination city. |
| `destinations[].image_url` | Direct URL to a representative thumbnail image for the city. |
| `destinations[].url` | Direct URL to the city's landing page on Agoda. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the data was captured. |
| `origin` | Two-letter ISO 3166-1 alpha-2 country code representing the traveler origin. |

### Notes

- The `origin` parameter requires a two-letter ISO 3166-1 alpha-2 country code format.
- Use the `scope` parameter to toggle between domestic and international destinations.
- Returned `city_id` values can be used to query hotel listings directly via [agoda/search](/apis/agoda/search) without using [agoda/suggest](/apis/agoda/suggest).
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/top-destinations.json`](../../../catalog/models/agoda/top-destinations.json) · Store page: https://www.sandbase.ai/model/agoda/top-destinations
