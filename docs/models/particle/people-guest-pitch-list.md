# Particle People Guest Pitch List API: pricing, parameters and code examples

`particle/people-guest-pitch-list` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to build a pitch list for a guest: the shows most like the ones that already booked them, with the venues to cite.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest-pitch-list", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-pitch-list', {'id': 'ryan-day'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-pitch-list", {
  "id": "ryan-day"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-pitch-list", sandbase.Params{
	"id": "ryan-day",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest-pitch-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommendation, the person's own shows that led to it.  |

## Details

The Particle People Guest Pitch List API returns a ranked list of podcasts a person has not yet appeared on, scored by similarity to shows that have previously booked them. It requires a person slug, knowledge-graph entity slug, or encoded person ID, with optional pagination and inclusion parameters. If the individual has no recorded guest bookings, the response returns an empty data array.

### Use cases

- Assemble targeted podcast outreach lists for guests based on their historical appearance profile.
- Identify high-affinity shows where a guest has never been interviewed.
- Prioritize outreach using similarity scores, audience popularity, and chart appearance counts.
- Filter prospective podcast venues by content safety using brand suitability tiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-pitch-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `include` | string | No | Pass via to attach, per recommendation, the person's own shows that led to it. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "band": "strong",
      "chart_count": 104,
      "last_episode_at": "2026-12-14T07:54:57Z",
      "podcast": {
        "id": "4AaLDQwJJk2DnJ1lrVJTda",
        "image_url": "https://cdn.particle.pro/url/media/89099d12-03f4-5c4c-93d2-b7ecf9c67d02/c5f9333e47ccd60ff1e24c098adfcce0d42e7a024bdc653da7e018a396d25b1f",
        "popularity": 0.9996808374824461,
        "publisher": {
          "id": "3IbHtiUpQzC6GN0E0pwDhW",
          "name": "Barstool Sports",
          "slug": "barstool-sports"
        },
        "slug": "pardon-my-take",
        "title": "Pardon My Take"
      },
      "score": 0.999637449884528,
      "suitability_tier": "LIMITED"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination cursor string to pass into subsequent requests to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional recommendation records exist beyond the current page. |
| `data[].score` | A normalized decimal score measuring how closely the show matches the person's previous booking profile. |
| `data[].band` | A categorical strength grouping for the recommendation, such as 'strong'. |
| `data[].chart_count` | The total number of chart placements or rankings recorded for the podcast. |
| `data[].last_episode_at` | An ISO 8601 timestamp representing the publish time of the podcast's most recent episode. |
| `data[].suitability_tier` | A brand safety rating indicating content suitability, such as 'SAFE', 'LIMITED', or 'SENSITIVE'. |
| `data[].podcast.id` | The unique identifier string for the recommended podcast. |
| `data[].podcast.popularity` | A normalized decimal float reflecting the show's overall reach and popularity. |
| `data[].podcast.publisher.name` | The name of the publishing organization or network producing the podcast. |

### Notes

- Pass a person slug, entity slug, or encoded person ID in the 'id' parameter; the response data will be empty if the person has no past guest appearances.
- Use 'cursor' from previous responses alongside identical query parameters to paginate through result sets up to the specified 'limit'.
- Setting 'include' to 'via' adds the specific previous show appearances that triggered each recommendation.
- To review the historical appearances that power these recommendations, use [particle/people-guest-appearances](/apis/particle/people-guest-appearances) or check [particle/people-guest-shows](/apis/particle/people-guest-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-pitch-list.json`](../../../catalog/models/particle/people-guest-pitch-list.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-pitch-list
