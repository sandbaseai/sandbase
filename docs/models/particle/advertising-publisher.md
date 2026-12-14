# Particle Advertising Publisher API: pricing, parameters and code examples

`particle/advertising-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how a network is monetised and who buys across it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

The Particle Advertising Publisher API returns network-level monetization and advertising metrics across a publisher's entire podcast catalog. It takes a single publisher ID or slug to generate summary statistics, read-type splits, and top advertising sponsors. Output includes catalog ad volume, active coverage rates, and network buyer metrics.

### Use cases

- Analyze the balance between host-read and pre-recorded ad formats across a podcast network.
- Evaluate network-wide monetization health by inspecting active podcast coverage and ad frequency.
- Identify the leading sponsors purchasing ad placements across a publisher's full roster of shows.
- Measure network buyer adoption by seeing how many distinct advertisers purchase inventory across multiple network shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "iheartpodcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ads_per_active_podcast": 1983.3979328165374,
  "coverage": {
    "active_coverage": 0.7771084337349398,
    "active_podcasts": 387,
    "total_podcasts": 498
  },
  "episode_reach": 77771,
  "network_buyers_count": 52,
  "publisher": {
    "id": "bvj125PtZl0wGlioOSGOS",
    "name": "iHeartPodcasts",
    "slug": "iheartpodcasts"
  },
  "read_type_breakdown": {
    "host_read": 348136,
    "pre_recorded": 419439
  },
  "top_sponsors": [
    {
      "ad_count": 21403,
      "company_id": "chatgpt.com",
      "episode_count": 12513,
      "podcast_coverage": 283,
      "sponsor_id": "6b3NZoOs4u5CCDdPaK838Z",
      "sponsor_name": "ChatGPT"
    }
  ],
  "total_ads": 767575,
  "unique_sponsors": 5418
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ads_per_active_podcast` | The average number of recorded advertisements per actively monetized podcast across the network. |
| `coverage.active_coverage` | The ratio of active podcasts with advertising to total podcasts in the network, expressed as a decimal between 0 and 1. |
| `coverage.total_podcasts` | The total number of podcast shows associated with the publisher catalog. |
| `network_buyers_count` | The total count of distinct advertisers that run ad campaigns across multiple shows in the publisher network. |
| `read_type_breakdown.host_read` | The total number of host-read advertisement placements detected across the catalog. |
| `read_type_breakdown.pre_recorded` | The total number of dynamic or pre-recorded advertisement placements detected across the catalog. |
| `top_sponsors[].sponsor_name` | The commercial name of the sponsor or advertiser. |
| `top_sponsors[].podcast_coverage` | The count of distinct podcast shows within the network that carried advertisements for this sponsor. |
| `total_ads` | The total aggregate count of all advertisements identified across the entire publisher catalog. |
| `unique_sponsors` | The total number of distinct sponsor brands detected across the publisher catalog. |

### Notes

- Accepts either an internal publisher ID or a URL-friendly publisher slug in the `id` field.
- To see individual shows ranked by advertising volume rather than network totals, use [particle/advertising-publisher-shows](/apis/particle/advertising-publisher-shows).
- To view the full list of sponsors across the publisher instead of just the top ranking ones, query [particle/advertising-publisher-sponsors](/apis/particle/advertising-publisher-sponsors).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher.json`](../../../catalog/models/particle/advertising-publisher.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher
