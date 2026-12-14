# Particle Podcasts Publisher Shows API: pricing, parameters and code examples

`particle/podcasts-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to walk a network's catalogue by audience.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-publisher-shows", "id": "iheartpodcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-publisher-shows', {'id': 'iheartpodcasts'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-publisher-shows", {
  "id": "iheartpodcasts"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-publisher-shows", sandbase.Params{
	"id": "iheartpodcasts",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This endpoint returns the podcast catalog for a specified publisher ordered by audience popularity. Requests require a publisher identifier or slug, with optional pagination controls via limit and cursor parameters.

### Use cases

- List all shows produced by a network from most to least popular.
- Retrieve high-level metadata and RSS feed URLs for a publisher's entire podcast lineup.
- Identify recurring hosts and entity details associated with a network's top shows.
- Traverse a publisher's catalog using cursor-based pagination for inventory indexing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-publisher-shows" \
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
      "bias": "LEANS_LEFT",
      "description": "If you've ever wanted to know about champagne, satanism, the Stonewall Uprising, chaos theory, LSD, El Nino, true crime and Rosa Parks, then look no further....",
      "episode_count": 2913,
      "explicit": false,
      "id": "4WGTwFJBPRAhtN6pdgETNu",
      "image_url": "https://cdn.particle.pro/url/media/9486d50c-eb78-591c-a1b2-3beb07bb0b4e/c2ddf6c37a511a95c058d435c79fdf07938368af7cb562cdb40452f57065eadc",
      "language": "en-US",
      "popularity": 0.9997659474871271,
      "slug": "stuff-you-should-know",
      "speakers": [
        {
          "entity": {
            "description": "Television host",
            "id": "1GmOP1C2YU12vpWOz2",
            "image_url": "https://content.api.news/v3/images/bin/08224089e77dfedb3bdafc3ee19a9e21",
            "name": "Josh Clark",
            "slug": "josh-clark"
          },
          "name": "Josh Clark",
          "occurrences": 2255,
          "role": "HOST"
        }
      ],
      "title": "Stuff You Should Know",
      "url": "https://omnycontent.com/d/playlist/e73c998e-6e60-432f-8610-ae210140c5b1/A91018A4-EA4F-4130-BF55-AE270180C327/44710ECC-10BB-48D1-93C7-AE270180C33E/podcast.rss"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string token passed to the cursor query parameter to fetch the next page of results. |
| `has_more` | A boolean indicating whether additional records exist beyond the current page. |
| `data[].id` | The unique identifier string for the podcast show. |
| `data[].title` | The display name of the podcast show. |
| `data[].popularity` | The popularity score of the show represented as a floating-point number between 0 and 1. |
| `data[].episode_count` | The total number of episodes published under this show. |
| `data[].bias` | The assessed political or editorial bias classification for the show, such as LEANS_LEFT. |
| `data[].speakers[].name` | The name of a recurring speaker or host on the podcast. |
| `data[].speakers[].occurrences` | The number of recorded episodes in which the speaker has appeared. |
| `data[].url` | The direct URL to the show's RSS podcast feed. |

### Notes

- Accepts either an alphanumeric publisher ID or a URL slug (such as 'iheartpodcasts') in the id parameter.
- Pagination is handled via an opaque string cursor; preserve all initial query parameters when requesting subsequent pages.
- To view the same publisher catalog ranked by advertising volume rather than audience size, use [particle/advertising-publisher-shows](/apis/particle/advertising-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-publisher-shows.json`](../../../catalog/models/particle/podcasts-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-publisher-shows
