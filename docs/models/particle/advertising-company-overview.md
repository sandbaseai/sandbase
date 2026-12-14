# Particle Advertising Company Overview API: pricing, parameters and code examples

`particle/advertising-company-overview` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for a company's podcast advertising footprint in one call, across all its brands.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-overview", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-overview', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-overview", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-overview", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |

## Details

The Particle Advertising Company Overview API returns aggregated podcast advertising metrics and recent ad placements for a specified company. It accepts a company identifier—such as a slug, domain name, or ID—along with optional ISO 8601 date filters. The response aggregates data across all sponsor profiles associated with that company.

### Use cases

- Assess a competitor's total podcast sponsorship volume and recent ad creative strategy.
- Evaluate whether a brand primarily uses host-read endorsements or pre-recorded audio ads.
- Determine a brand's unique podcast and episode reach over a given historical window.
- Identify specific podcast shows where a target advertiser has recently bought placements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_id": "nvidia.com",
  "episode_reach": 91,
  "podcast_reach": 32,
  "read_type_breakdown": {
    "host_read": 106,
    "pre_recorded": 2
  },
  "recent_ads": [
    {
      "company": {
        "description": "Nvidia is a leading developer of graphics processing units. Traditionally, GPUs were used to enhance the experience on computing platforms, most notably in g...",
        "domain": "nvidia.com",
        "id": "nvidia.com",
        "name": "Nvidia",
        "slug": "nvidia"
      },
      "created_at": "2026-12-13T20:21:21.065592Z",
      "duration_seconds": 57.235,
      "end_seconds": 3283.589,
      "id": "640lzk3rraMFMzmJseJ2qp",
      "offer_description": "None mentioned",
      "placement_type": "MID_ROLL",
      "podcast": {
        "id": "5VzXkUq9aZ41HP4PdflJL4",
        "image_url": "https://megaphone-images.spotifycdn.com/podcasts/52213fee-be4d-11f1-a69f-97c8857930c7/image/66f2fd5cd9300c45ca7394f621e04d3e.jpg?max-w=3000&max-h=3000&fit=cr...",
        "popularity": 0.2585429167198604,
        "slug": "alex-finn",
        "title": "Alex Finn"
      },
      "product": "DGX Spark",
      "read_type": "HOST_READ",
      "sponsor_id": "w6z9UiJAyNpTQZViwFIom",
      "sponsor_name": "NVIDIA",
      "start_seconds": 3226.354,
      "url": "https://radar.particle.pro/podcasts/alex-finn/episodes/live-anthropic-bans-openclaw-its-over?t=3226.4"
    }
  ],
  "slug": "nvidia",
  "total_ads": 108
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_id` | The primary identifier or root domain associated with the company. |
| `episode_reach` | The total number of unique podcast episodes containing ads from this company. |
| `podcast_reach` | The total number of unique podcast shows featuring advertisements from this company. |
| `total_ads` | The total count of recorded ad placements across all associated sponsor profiles. |
| `read_type_breakdown.host_read` | The count of ads delivered directly by podcast hosts. |
| `read_type_breakdown.pre_recorded` | The count of ads inserted as pre-recorded audio clips. |
| `recent_ads[].placement_type` | The position of the ad within the episode, such as PRE_ROLL, MID_ROLL, or POST_ROLL. |
| `recent_ads[].duration_seconds` | The duration of the ad placement in seconds. |
| `recent_ads[].start_seconds` | The timestamp in seconds indicating when the ad begins within the episode audio. |
| `recent_ads[].podcast.title` | The title of the podcast show where the ad placement occurred. |

### Notes

- The `id` parameter accepts a company slug (such as `nvidia`), a domain name (`nvidia.com`), or an internal company ID.
- Date parameters `since` and `until` require ISO 8601 timestamps or bare dates; a bare date is evaluated across the entire UTC day.
- To retrieve a full breakdown of specific shows airing a company's ads rather than an overview, use [particle/advertising-company-shows](/apis/particle/advertising-company-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-overview.json`](../../../catalog/models/particle/advertising-company-overview.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-overview
