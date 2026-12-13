# BidNet List Locations API: pricing, parameters and code examples

`bidnet/list-locations` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up a state's `location_id` or compare open-bid volume across states.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/list-locations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/list-locations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/list-locations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/list-locations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bidnet/list-locations` with the body above minus `model`.

## Details

The states and territories BidNet Direct files solicitations under, with the live count of open bids in each and the `location_id` that `search_solicitations` takes (from `/public/solicitations/categories/byLocations`).

### When to use

Look up a state's `location_id` or compare open-bid volume across states.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 56,
  "locations": [
    {
      "id": "19",
      "listing_url": "https://www.bidnetdirect.com/public/solicitations/alabama-19",
      "name": "Alabama",
      "open_count": 268,
      "slug": "alabama",
      "slug_id": "alabama-19"
    }
  ],
  "observed_at_ms": 1791631963435,
  "source_url": "https://www.bidnetdirect.com/public/solicitations/categories/byLocations"
}
```

### Notes

- Data comes from BidNet through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-locations.json`](../../../catalog/models/bidnet/list-locations.json) · Store page: https://www.sandbase.ai/model/bidnet/list-locations
