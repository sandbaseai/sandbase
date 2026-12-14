# BidNet List Locations API: pricing, parameters and code examples

`bidnet/list-locations` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up a state's `location_id` or compare open-bid volume across states.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API returns the full list of US states and territories covered by BidNet Direct, along with the current count of open bids in each. It requires no request parameters. The returned identifiers can be used to scope queries in other endpoints.

### Use cases

- Retrieve a state or territory's ID to filter solicitation queries.
- Compare open procurement bid volumes across different states.
- Build state-level navigation menus linking to BidNet solicitation portals.
- Track which jurisdictions currently have zero active solicitations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 56,
  "locations": [
    {
      "id": "19",
      "listing_url": "https://www.bidnetdirect.com/public/solicitations/alabama-19",
      "name": "Alabama",
      "open_count": 250,
      "slug": "alabama",
      "slug_id": "alabama-19"
    }
  ],
  "observed_at_ms": 1797168772529,
  "source_url": "https://www.bidnetdirect.com/public/solicitations/categories/byLocations"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of states and territories returned in the response. |
| `locations[].id` | The unique numeric identifier string for the location, used as a filter parameter in solicitation searches. |
| `locations[].name` | The display name of the state or territory. |
| `locations[].open_count` | The number of active, open solicitations currently filed under this location. |
| `locations[].listing_url` | The public BidNet URL displaying all solicitations for this location. |
| `locations[].slug` | The URL-friendly lowercase name of the location. |
| `locations[].slug_id` | The combined slug and ID string used in the listing page URL path. |
| `observed_at_ms` | The timestamp when the location data was retrieved, formatted as milliseconds since the Unix epoch. |
| `source_url` | The origin URL from which the location counts were collected. |

### Notes

- The request body is empty; this endpoint takes no input arguments and does not paginate.
- Pass the returned `locations[].id` values to [bidnet/search-solicitations](/apis/bidnet/search-solicitations) to search bids within a specific state or territory.
- Locations with no active postings are included in the results with an `open_count` of 0.
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-locations.json`](../../../catalog/models/bidnet/list-locations.json) · Store page: https://www.sandbase.ai/model/bidnet/list-locations
