# BidNet List Categories API: pricing, parameters and code examples

`bidnet/list-categories` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up a sector's `category_id` or compare open-bid volume across sectors.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/list-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/list-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/list-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/list-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bidnet/list-categories` with the body above minus `model`.

## Details

Returns the complete list of NAICS-sector procurement categories from BidNet Direct along with the live count of open solicitations in each. It requires no request parameters or body. The returned category identifiers can be used to filter queries in search endpoints.

### Use cases

- Retrieve valid category identifiers to filter results in bidnet/search-solicitations.
- Compare open solicitation volume across different industry sectors.
- Populate category dropdowns or sector filters in procurement dashboards.
- Monitor shifts in active bid counts across major NAICS procurement sectors over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "id": "321989",
      "listing_url": "https://www.bidnetdirect.com/public/solicitations/accommodation-and-food-services-321989",
      "name": "Accommodation and Food Services",
      "open_count": 270,
      "slug": "accommodation-and-food-services",
      "slug_id": "accommodation-and-food-services-321989"
    }
  ],
  "count": 20,
  "observed_at_ms": 1797168772382,
  "source_url": "https://www.bidnetdirect.com/public/solicitations/categories/byCategories"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories[]` | List of industry sector categories currently tracking solicitations. |
| `categories[].id` | Unique numeric category identifier as a string, used for filtering searches. |
| `categories[].name` | Display name of the category or industry sector. |
| `categories[].open_count` | Total number of open, active solicitations currently listed in this category. |
| `categories[].slug` | URL-friendly string representation of the category name. |
| `categories[].slug_id` | Hyphenated combination of the category slug and numeric ID used in BidNet URLs. |
| `categories[].listing_url` | BidNet public web page URL displaying bids filed under this category. |
| `count` | Total number of category entries returned in the categories array. |
| `observed_at_ms` | Timestamp when category counts were recorded, in milliseconds since the Unix epoch. |

### Notes

- This endpoint takes an empty JSON object `{}` and does not accept any query parameters.
- Use the returned `categories[].id` values to restrict queries in [bidnet/search-solicitations](/apis/bidnet/search-solicitations).
- All available categories are returned in a single array without pagination.
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-categories.json`](../../../catalog/models/bidnet/list-categories.json) · Store page: https://www.sandbase.ai/model/bidnet/list-categories
