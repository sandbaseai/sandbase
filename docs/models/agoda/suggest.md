# Agoda Suggest API: pricing, parameters and code examples

`agoda/suggest` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to turn a place or property name into Agoda ids.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/suggest", "query": "Landmark 81"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/suggest', {'query': 'Landmark 81'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/suggest", {
  "query": "Landmark 81"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/suggest", sandbase.Params{
	"query": "Landmark 81",
})
```

Same call via the path form: `POST /v1/api/agoda/suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Free text: a city, landmark, area or property name.  |
| `origin` | string |  | Traveller origin country (ISO 3166-1 alpha-2) Agoda ranks suggestions for. Default US. Pattern: ^[A-Za-z]{2}$.  |

## Details

Agoda's search-box suggestions for a free-text query: cities, areas, landmarks, airports and properties with their Agoda ids. Landmark and city ids feed `search`; property ids feed `property_rooms`, `property_reviews` and `property_faq`.

### When to use

Start here to turn a place or property name into Agoda ids.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Landmark 81"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `origin` | string | No | Traveller origin country (ISO 3166-1 alpha-2) Agoda ranks suggestions for. Default US. Pattern: ^[A-Za-z]{2}$. |
| `query` | string | Yes | Free text: a city, landmark, area or property name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 6,
  "observed_at_ms": 1797150516442,
  "origin": "US",
  "query": "Landmark 81",
  "results": [
    {
      "category": "Property",
      "city_id": 13170,
      "city_name": "Ho Chi Minh City",
      "country_code": "VN",
      "country_id": 38,
      "geo_hierarchy": "Ho Chi Minh City, Vietnam",
      "image_url": "https://pix6.agoda.net/hotelImages/66755965/0/6faabac7d309bb42890b75c0015dde02.jpg?ce=0",
      "is_property": true,
      "kind": "property",
      "name": "Landmark 81 & Vinhomes - ZEN Saigon Citypoint",
      "object_id": 66755965,
      "object_type_id": 32,
      "page_type_id": 103,
      "property_count": null,
      "search_type": 4,
      "search_url": "https://www.agoda.com/search?city=13170&hotel=66755965&selectedproperty=66755965"
    }
  ],
  "source_url": "https://www.agoda.com/api/cronos/search/GetUnifiedSuggestResult/3/1/1/0/en-us/?searchText=Landmark%2081&origin=US&cid=-1&pageTypeId=1&logTypeId=1&isHotelLand..."
}
```

### Notes

- Data comes from Agoda through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/suggest.json`](../../../catalog/models/agoda/suggest.json) · Store page: https://www.sandbase.ai/model/agoda/suggest
