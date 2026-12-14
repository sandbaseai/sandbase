# TMDB Search API: pricing, parameters and code examples

`tmdb/search` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a title or person name to a TMDB id and media type before calling get_title, get_credits, get_watch_providers, get_release_dates, get_person or get_season.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/search", "query": "inception"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/search', {'query': 'inception'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/search", {
  "query": "inception"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/search", sandbase.Params{
	"query": "inception",
})
```

Same call via the path form: `POST /v1/api/tmdb/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Title or person name to search for; must contain a non-whitespace character.  |
| `media_type` | string |  | Keep only hits of this media type; default `multi` keeps every type.  |

## Details

The TMDB Search API queries TMDB for movies, TV shows, and people matching a text string. It accepts a search term and an optional media type filter, returning the first page of up to 20 hits per type. Each match contains core identifiers, metadata, and poster URLs to resolve titles or people before requesting detailed records.

### Use cases

- Resolve a movie or show name to a TMDB ID before fetching full details with [tmdb/get-title](/apis/tmdb/get-title).
- Look up a person's TMDB ID by name to retrieve their filmography via [tmdb/get-person](/apis/tmdb/get-person).
- Display autocomplete search suggestions with posters and release years inside a media application.
- Match localized titles and original titles against user input to find the correct media entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "inception"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `media_type` | string | No | Keep only hits of this media type; default `multi` keeps every type. |
| `query` | string | Yes | Title or person name to search for; must contain a non-whitespace character. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "media_type": "multi",
  "observed_at_ms": 1797197052609,
  "query": "inception",
  "results": [
    {
      "known_for": [],
      "known_for_department": null,
      "media_type": "movie",
      "original_title": "Inception",
      "overview": "Cobb, a skilled thief who commits corporate espionage by infiltrating the subconscious of his targets is offered a chance to regain his old life as payment f...",
      "popularity": 62.746,
      "poster_url": "https://media.themoviedb.org/t/p/w500/ljsZTbVsrQSqZgWeep2B1QiDKuh.jpg",
      "release_date": "2010-07-16",
      "title": "Inception",
      "tmdb_id": 27205,
      "url": "https://www.themoviedb.org/movie/27205",
      "vote_average": 8.373,
      "vote_count": 41004,
      "year": 2010
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `media_type` | The media type filter applied to the search query, defaulting to 'multi'. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the search was executed. |
| `query` | The text query submitted for the search. |
| `results[].tmdb_id` | Unique integer identifier for the media item or person on TMDB. |
| `results[].media_type` | Specific entity type of the result, such as 'movie', 'tv', or 'person'. |
| `results[].title` | Display title of the media entry or full name of the person. |
| `results[].original_title` | Original untranslated title of the media item. |
| `results[].release_date` | Initial release date of the media formatted as YYYY-MM-DD, or null if unknown. |
| `results[].vote_average` | User rating score out of 10, which can be null if not populated by the search index. |
| `results[].poster_url` | Full HTTPS image URL for the promotional poster, or null if unavailable. |

### Notes

- The query parameter must contain at least one non-whitespace character, and unknown searches return an empty list.
- The API returns only the first page of results (up to 20 items per media type); coverage is partial if total matches exceed 20.
- Score and popularity metrics (`vote_average`, `vote_count`, and `popularity`) may return as null; use [tmdb/get-title](/apis/tmdb/get-title) to retrieve guaranteed metrics for specific titles.
- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/search.json`](../../../catalog/models/tmdb/search.json) · Store page: https://www.sandbase.ai/model/tmdb/search
