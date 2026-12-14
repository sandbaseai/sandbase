# BidNet List Agencies API: pricing, parameters and code examples

`bidnet/list-agencies` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Enumerate the buyers (school districts, cities, counties, utilities) that post through a state purchasing group.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/list-agencies", "state_slug": "alaska"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/list-agencies', {'state_slug': 'alaska'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/list-agencies", {
  "state_slug": "alaska"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/list-agencies", sandbase.Params{
	"state_slug": "alaska",
})
```

Same call via the path form: `POST /v1/api/bidnet/list-agencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `state_slug` | string | yes | State portal path prefix, e.g. `colorado`, `mitn`, `new-york`. Pattern: ^[A-Za-z0-9-]+$.  |

## Details

This API returns participating public procurement agencies—such as cities, counties, school districts, and utilities—associated with a given BidNet state purchasing group. It requires a `state_slug` path prefix identifying the target portal, such as `alaska`, `colorado`, or `mitn`. The response includes agency names, IDs, logo URLs, and direct profile links.

### Use cases

- Compile a directory of local government agencies actively procuring through a state purchasing network.
- Map agency organization IDs to filter or match bids found via [BidNet Search Solicitations](/apis/bidnet/search-solicitations).
- Populate vendor dashboards with agency names, profile links, and logo images.
- Audit which municipal entities and regional districts participate in a specific state buying portal.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/list-agencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state_slug": "alaska"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `state_slug` | string | Yes | State portal path prefix, e.g. `colorado`, `mitn`, `new-york`. Pattern: ^[A-Za-z0-9-]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agencies": [
    {
      "agency_slug": "fairbanksnorthstarborough",
      "logo_url": "https://www.bidnetdirect.com/public/organizations/851919055/logofile/normal/851898359",
      "name": "Fairbanks North Star Borough",
      "organization_id": "851919055",
      "state_slug": "alaska",
      "url": "https://www.bidnetdirect.com/alaska/fairbanksnorthstarborough"
    }
  ],
  "count": 2,
  "observed_at_ms": 1797168772524,
  "page_count": 1,
  "purchasing_group": "Participating Local Government Agencies",
  "purchasing_group_id": "845217101",
  "source_url": "https://www.bidnetdirect.com/alaska/participating-buyers",
  "state_slug": "alaska"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `agencies[].agency_slug` | The URL slug identifying the agency within the state portal. |
| `agencies[].logo_url` | The web URL pointing to the agency's logo image. |
| `agencies[].name` | The official display name of the participating agency. |
| `agencies[].organization_id` | The unique numeric ID string assigned to the agency. |
| `agencies[].url` | The full URL to the agency's portal page on BidNet. |
| `count` | The total number of agencies included in the response array. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the agency listings were captured. |
| `page_count` | The total number of buyer pages available on the portal, indicating partial coverage when greater than 1. |
| `purchasing_group` | The display name of the state purchasing group. |
| `state_slug` | The state portal path prefix supplied in the request. |

### Notes

- The `state_slug` parameter accepts hyphenated alphanumeric strings matching state portal prefixes (e.g., `colorado`, `mitn`, `new-york`); unmapped slugs return a `not_found` response.
- This endpoint returns only the first 48 agency tiles; if `page_count` is greater than 1, the response provides partial coverage of the purchasing group.
- Agency identifiers from this endpoint can be used to track specific buyers using [BidNet Search Solicitations](/apis/bidnet/search-solicitations).
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/list-agencies.json`](../../../catalog/models/bidnet/list-agencies.json) · Store page: https://www.sandbase.ai/model/bidnet/list-agencies
