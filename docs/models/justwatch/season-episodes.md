# JustWatch Season Episodes API: pricing, parameters and code examples

`justwatch/season-episodes` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

With a tss… season id from title_detail `seasons`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/season-episodes", "season_id": "tss231438"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/season-episodes', {'season_id': 'tss231438'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("justwatch/season-episodes", {
  "season_id": "tss231438"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "justwatch/season-episodes", sandbase.Params{
	"season_id": "tss231438",
})
```

Same call via the path form: `POST /v1/api/justwatch/season-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `language` | string |  | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$.  |
| `season_id` | string | yes | Season id (tss<n>) from title_detail. Pattern: ^tss[0-9]{1,12}$.  |

## Details

Returns the episode list for a single TV season along with per-episode release statuses and streaming offers for a target country. It requires a season identifier starting with 'tss' and optionally accepts ISO country and language codes, pagination limits, and offsets.

### Use cases

- Check streaming availability and deep links for individual episodes in a season.
- Display a TV show's episode guide including runtimes, numbers, and plot summaries.
- Verify whether specific episodes have been released or remain unreleased.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/season-episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"season_id": "tss231438"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `language` | string | No | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$. |
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |
| `season_id` | string | Yes | Season id (tss<n>) from title_detail. Pattern: ^tss[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "episodes": [
    {
      "episode_number": 1,
      "id": "tse4273800",
      "is_released": true,
      "object_id": 4273800,
      "offer_count": 8,
      "offers": [
        {
          "available_from": "2026-09-16T01:00:00Z",
          "available_to": "2026-12-16T02:00:00Z",
          "country": "US",
          "currency": "USD",
          "date_created": "2026-09-16",
          "element_count": 0,
          "id": "b2Z8dHNlNDI3MzgwMDpVUzphbXA6ZnJlZTo0aw==",
          "monetization_type": "FREE",
          "presentation_type": "_4K",
          "provider": {
            "clear_name": "Amazon Prime Video",
            "icon_url": "https://images.justwatch.com/icon/322992749/s100/amazonprime.jpeg",
            "package_id": 9,
            "short_name": "amp",
            "slug": "amazon-prime-video",
            "technical_name": "amazonprime"
          },
          "retail_price": null,
          "retail_price_value": null,
          "url": "https://watch.amazon.com/detail?gti=amzn1.dv.gti.6bfbde87-5fff-4b2d-9358-81c4dfeddf30"
        }
      ],
      "runtime": 53,
      "season_number": 1,
      "short_description": "River Cartwright is ousted from MI5 and finds himself in a place worse than purgatory: Slough House, dumping ground for failed spies.",
      "title": "Failure's Contagious"
    }
  ],
  "full_path": "/us/tv-show/slow-horses/season-1",
  "language": "en",
  "next_offset": null,
  "observed_at_ms": 1797167838144,
  "offset": 0,
  "season_id": "tss231438",
  "season_number": 1,
  "show": {
    "full_path": "/us/tv-show/slow-horses",
    "id": "ts131317",
    "title": "Slow Horses",
    "url": "https://www.justwatch.com/us/tv-show/slow-horses"
  },
  "title": "Season 1",
  "total_episode_count": 6,
  "url": "https://www.justwatch.com/us/tv-show/slow-horses/season-1"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_episode_count` | Total number of episodes in the season. |
| `episodes[].episode_number` | Sequential number of the episode within the season. |
| `episodes[].is_released` | Boolean flag indicating whether the episode has been officially released. |
| `episodes[].runtime` | Running time of the episode in minutes. |
| `episodes[].offers[].presentation_type` | Video quality standard of the offer, such as _4K. |
| `episodes[].offers[].provider.clear_name` | Human-readable brand name of the streaming platform. |
| `episodes[].offers[].url` | Direct URL to play or view the episode on the provider service. |
| `show.title` | Title of the parent TV series. |

### Notes

- Obtain the required `season_id` (`tss...`) from the `seasons` array returned by [justwatch/title-detail](/apis/justwatch/title-detail).
- Use `limit` and `offset` for pagination when a season has more episodes than the response limit; `next_offset` indicates if further pages exist.
- `country` must be an uppercase ISO 3166-1 alpha-2 code, and `language` must be a two-letter lowercase ISO 639-1 code.
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/season-episodes.json`](../../../catalog/models/justwatch/season-episodes.json) · Store page: https://www.sandbase.ai/model/justwatch/season-episodes
