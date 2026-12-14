# Particle Advertising Sponsor Shows API: pricing, parameters and code examples

`particle/advertising-sponsor-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for where an advertiser buys: the canonical footprint of one sponsor, or of a whole company across its brands.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-shows", "id": "betterhelp.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-shows', {'id': 'betterhelp.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-shows", {
  "id": "betterhelp.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-shows", sandbase.Params{
	"id": "betterhelp.com",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This endpoint returns the podcast shows where a given sponsor or company advertises, ordered by the number of episodes containing placements. Requests require a sponsor ID, company ID, company slug, or domain. Supplying a company identifier aggregates advertising activity across all child sponsor brands associated with that organization.

### Use cases

- Audit the primary podcast titles an advertiser sponsors across their media campaigns.
- Compare total ad impressions and episode reach across different shows for a target competitor.
- Check the last detected advertising date to verify if a sponsor is actively buying on a show.
- Map out the publisher networks that receive ad spend from a multi-brand parent company.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "betterhelp.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 1244,
      "episode_count": 1022,
      "last_seen_at": "2026-12-10T17:00:00Z",
      "podcast": {
        "id": "26VzWnvKoj3lEMTsRgUNIH",
        "image_url": "https://cdn.particle.pro/url/media/452ab79e-71ab-5bf3-9ea3-c0ad5cb3ff19/55d5ef51f3676cfaf1bffb9b05a17a1abc226dc11bda791f4a4be6b21908b803",
        "popularity": 0.997170092344355,
        "publisher": {
          "id": "bvj125PtZl0wGlioOSGOS",
          "name": "iHeartPodcasts",
          "slug": "iheartpodcasts"
        },
        "slug": "the-bobby-bones-show",
        "title": "The Bobby Bones Show"
      }
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination token to pass into the next request to fetch the following page. |
| `has_more` | Boolean indicating whether additional records exist beyond the current page. |
| `data[].ad_count` | Total number of ad placements detected for this sponsor on the podcast. |
| `data[].episode_count` | Total number of unique episodes on the podcast that carried ads for this sponsor. |
| `data[].last_seen_at` | ISO 8601 timestamp of the most recent episode release featuring an ad from this sponsor. |
| `data[].podcast.id` | Unique alphanumeric identifier for the podcast show. |
| `data[].podcast.title` | Title of the podcast show. |
| `data[].podcast.popularity` | Relative popularity score of the podcast show, scaled between 0 and 1. |
| `data[].podcast.publisher.name` | Name of the publisher or network hosting the podcast. |

### Notes

- Date filters 'since' and 'until' accept ISO 8601 formatted strings; using a date without a time component filters across the entire UTC day.
- Pagination is handled via 'cursor' and 'limit'; pass the returned 'cursor' string along with your original filter parameters to advance through pages.
- To view advertising distribution aggregated at the publisher level rather than by individual shows, use [Particle Advertising Sponsor Publishers](/apis/particle/advertising-sponsor-publishers).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor-shows.json`](../../../catalog/models/particle/advertising-sponsor-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-shows
