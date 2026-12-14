# Particle Advertising Publisher Shows API: pricing, parameters and code examples

`particle/advertising-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for which of a network's shows carry the advertising.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-publisher-shows", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-publisher-shows', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-publisher-shows", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-publisher-shows", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Returns a publisher's podcast catalogue sorted by total ad count, focusing on monetization metrics rather than audience reach. It requires a publisher identifier or slug, with optional parameters for result limits and pagination cursors.

### Use cases

- Identify which shows within a network carry the largest advertising load.
- Evaluate the balance of host-read versus pre-recorded ads across a publisher's portfolio.
- Measure sponsor breadth per show by comparing unique sponsor totals across the network.
- Determine which network podcasts have the highest ad density per episode.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "iheartpodcasts"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "ad_count": 77497,
      "avg_ads_per_episode": 12.35208798214855,
      "episodes_with_ads": 6274,
      "podcast": {
        "id": "26VzWnvKoj3lEMTsRgUNIH",
        "image_url": "https://cdn.particle.pro/url/media/452ab79e-71ab-5bf3-9ea3-c0ad5cb3ff19/55d5ef51f3676cfaf1bffb9b05a17a1abc226dc11bda791f4a4be6b21908b803",
        "popularity": 0.997170092344355,
        "slug": "the-bobby-bones-show",
        "title": "The Bobby Bones Show"
      },
      "read_type_breakdown": {
        "host_read": 42156,
        "pre_recorded": 35341
      },
      "unique_sponsors": 995
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional pages of shows exist. |
| `data[].ad_count` | The total number of detected advertisements across the podcast's catalog. |
| `data[].avg_ads_per_episode` | The mean number of advertisements detected per episode. |
| `data[].episodes_with_ads` | The count of podcast episodes containing at least one advertisement. |
| `data[].podcast.id` | The unique identifier for the podcast show. |
| `data[].podcast.popularity` | A normalized popularity score for the podcast between 0 and 1. |
| `data[].read_type_breakdown.host_read` | The total count of advertisements delivered by the podcast host. |
| `data[].read_type_breakdown.pre_recorded` | The total count of pre-recorded or dynamically inserted advertisements. |
| `data[].unique_sponsors` | The number of distinct advertising brands detected on the podcast. |

### Notes

- The `id` parameter accepts either an alphanumeric publisher ID or a URL-friendly slug (such as `iheartpodcasts`).
- Pagination is handled via an opaque `cursor` string; when requesting subsequent pages, preserve the original filter parameters.
- To view the same publisher catalog ordered by listener reach rather than ad volume, use [particle/podcasts-publisher-shows](/apis/particle/podcasts-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-publisher-shows.json`](../../../catalog/models/particle/advertising-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-publisher-shows
