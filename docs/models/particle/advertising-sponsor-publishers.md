# Particle Advertising Sponsor Publishers API: pricing, parameters and code examples

`particle/advertising-sponsor-publishers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to tell network buys from per-show buys: a sponsor at 60 to 100 percent coverage of several publishers is buying bundles.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-publishers", "id": "betterhelp.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-publishers', {'id': 'betterhelp.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-publishers", {
  "id": "betterhelp.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-publishers", sandbase.Params{
	"id": "betterhelp.com",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-publishers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns the podcast publishers and networks an advertiser runs campaigns with, sorted by the volume of shows covered within each publisher's catalogue. It requires an advertiser identifier, such as a sponsor ID, company slug, domain, or company ID. It is primarily used to detect network-wide bundle buys versus individual show placements.

### Use cases

- Identify whether an advertiser is buying broad network bundles or individual podcast placements based on coverage share.
- Map out an advertiser's primary podcast publisher partners ranked by ad count and catalogue coverage.
- Track the timeline of an advertising partnership by checking the first and last recorded ad appearances on a network.
- Evaluate an advertiser's penetration across a specific publisher's total catalogue of shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-publishers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "betterhelp.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 2525,
      "coverage_share": 0.0963855421686747,
      "episode_reach": 1977,
      "first_seen_at": "2026-03-02T00:16:21.820168Z",
      "last_seen_at": "2026-12-14T09:17:03.502809Z",
      "podcast_coverage": 48,
      "publisher": {
        "id": "bvj125PtZl0wGlioOSGOS",
        "name": "iHeartPodcasts",
        "slug": "iheartpodcasts"
      },
      "publisher_podcast_count": 498
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].publisher.name` | Name of the podcast publisher or network. |
| `data[].ad_count` | Total count of detected ad placements for the sponsor across the publisher's shows. |
| `data[].episode_reach` | Number of unique podcast episodes across the network that contained an ad for this sponsor. |
| `data[].podcast_coverage` | Count of distinct podcast shows on this publisher that carried the sponsor's ads. |
| `data[].publisher_podcast_count` | Total number of podcast shows tracked in the publisher's catalogue. |
| `data[].coverage_share` | Proportion of the publisher's total catalogue carrying the sponsor's ads, as a float between 0 and 1. |
| `data[].first_seen_at` | UTC ISO 8601 timestamp when the sponsor's ads were first detected on this publisher. |
| `data[].last_seen_at` | UTC ISO 8601 timestamp when the sponsor's ads were most recently detected on this publisher. |
| `cursor` | Opaque pagination string to send in the cursor parameter of the next request. |
| `has_more` | Boolean indicating whether additional publisher records remain on subsequent pages. |

### Notes

- The id parameter accepts a sponsor ID, company ID, slug, or root domain (such as betterhelp.com); company references automatically aggregate across all child sponsor entities.
- Pagination is handled using cursor and limit; keep all original request parameters identical when passing a returned cursor.
- For show-level breakdown for a sponsor, see [particle/advertising-sponsor-shows](/apis/particle/advertising-sponsor-shows), or inspect a network's overall sponsor roster with [particle/advertising-publisher-sponsors](/apis/particle/advertising-publisher-sponsors).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor-publishers.json`](../../../catalog/models/particle/advertising-sponsor-publishers.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-publishers
