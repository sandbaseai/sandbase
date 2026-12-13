# BidNet List Categories API: pricing, parameters and code examples

`bidnet/list-categories` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up a sector's `category_id` or compare open-bid volume across sectors.

## Pricing

- **$0.01 per call** (USD)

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

The NAICS-sector categories BidNet Direct files solicitations under, with the live count of open bids in each and the `category_id` that `search_solicitations` takes (from `/public/solicitations/categories/byCategories`).

### When to use

Look up a sector's `category_id` or compare open-bid volume across sectors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "id": "321989",
      "listing_url": "https://www.bidnetdirect.com/public/solicitations/accommodation-and-food-services-321989",
      "name": "Accommodation and Food Services",
      "open_count": 228,
      "slug": "accommodation-and-food-services",
      "slug_id": "accommodation-and-food-services-321989"
    }
  ],
  "count": 20,
  "observed_at_ms": 1791631969342,
  "source_url": "https://www.bidnetdirect.com/public/solicitations/categories/byCategories"
}
```

### Notes

- Data comes from BidNet through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-categories.json`](../../../catalog/models/bidnet/list-categories.json) · Store page: https://www.sandbase.ai/model/bidnet/list-categories
