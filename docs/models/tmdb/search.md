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

Search TMDB for movies, TV shows and people by name through the site's search results page (the first page: up to 20 hits per media type, in the order the site lists them, matching translated and original titles). Each hit carries the TMDB id and media type needed by the other functions, the title, original title, year, release date, overview and poster; vote average, vote count and popularity come from the site's suggest endpoint and are null for hits it does not carry (get_title has every title's score). People carry their known-for department and up to three known-for titles. An unknown name returns an empty list; when the site counts more matches than the first page shows, coverage is partial.

### When to use

Resolve a title or person name to a TMDB id and media type before calling get_title, get_credits, get_watch_providers, get_release_dates, get_person or get_season.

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

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/search.json`](../../../catalog/models/tmdb/search.json) · Store page: https://www.sandbase.ai/model/tmdb/search
