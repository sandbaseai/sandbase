# Particle Advertising Show API: pricing, parameters and code examples

`particle/advertising-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for who sponsors a show and how heavily it is monetised.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |

## Details

This endpoint returns advertising summary statistics for a single podcast, including overall ad counts, average ads per episode, and a breakdown between host-read and pre-recorded ad spots. It also provides an aggregated list of the show's top sponsors and total unique advertiser count. The query requires a single identifier parameter, which accepts a Particle podcast ID, podcast slug, or numeric Apple collection ID.

### Use cases

- Assess how heavily a specific podcast is monetized by reviewing ad density per episode.
- Identify the primary brands that consistently sponsor a given show.
- Analyze a podcast's commercial format by comparing host-read ad volumes against pre-recorded spots.
- Benchmark advertiser diversity across shows using the total count of unique sponsors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "avg_ads_per_episode": 5.735438884331419,
  "episodes_with_ads": 2438,
  "podcast_id": "1T88vwYCcGD71j6IkLI3SQ",
  "podcast_slug": "the-daily",
  "read_type_breakdown": {
    "host_read": 4834,
    "pre_recorded": 9149
  },
  "top_sponsors": [
    {
      "ad_count": 3346,
      "company_id": "youtube.com",
      "episode_count": 1515,
      "slug": "youtube",
      "sponsor_id": "53KbadgcGwGHabDg5qDILd",
      "sponsor_name": "YouTube Premium"
    }
  ],
  "total_ads": 13983,
  "unique_sponsors": 375
}
```

### Response fields

| Field | Meaning |
|---|---|
| `avg_ads_per_episode` | Average number of advertisements detected per episode across the podcast. |
| `episodes_with_ads` | Total count of episodes that contain at least one detected advertisement. |
| `read_type_breakdown.host_read` | Total count of detected advertisements delivered directly by the podcast host. |
| `read_type_breakdown.pre_recorded` | Total count of detected advertisements delivered as pre-recorded audio inserts. |
| `top_sponsors[].sponsor_name` | Display name of the advertising sponsor. |
| `top_sponsors[].ad_count` | Total number of ad spots run by this sponsor on the podcast. |
| `top_sponsors[].episode_count` | Number of distinct episodes that featured this sponsor. |
| `total_ads` | Total number of advertisements tracked across all episodes of the show. |
| `unique_sponsors` | Total number of distinct sponsor entities that have advertised on the show. |

### Notes

- The id parameter accepts a Particle ID, an Apple collection ID, or a valid slug retrieved from other API responses; manually generated slugs return a 404 error.
- The top_sponsors array is restricted to the highest-volume advertisers; for an exhaustive list of all advertisers on a show, use [particle/advertising-show-sponsors](/apis/particle/advertising-show-sponsors).
- To identify unbooked brands that match the audience or sponsor profile of the show, query [particle/advertising-show-prospects](/apis/particle/advertising-show-prospects).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show.json`](../../../catalog/models/particle/advertising-show.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show
