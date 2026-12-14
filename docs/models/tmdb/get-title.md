# TMDB Get Title API: pricing, parameters and code examples

`tmdb/get-title` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Details of a known movie or show: when it came out, what it is about, who is in it, how it is rated, and whether TMDB shows it as streaming.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-title"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/get-title', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/get-title", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/get-title", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tmdb/get-title` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A themoviedb.org movie or TV URL (https://www.themoviedb.org/movie/220-east-of-eden); alternative to media_type + tmdb_id.  |
| `tmdb_id` | number |  | TMDB id of the movie or show.  |
| `media_type` | string |  | Required with tmdb_id when no url is given.  |

## Details

One movie or TV show from its TMDB page: title, original title, year, release / first and last air dates, tagline, overview, status, genres, certification, runtime, user score (percent and 0-10 average with vote count), poster and backdrop, homepage and JustWatch links, keywords, top-billed cast, featured crew (directors, writers, creators), networks and episode count for TV, budget and revenue for movies, and the page's streaming summary (e.g. 'Now Streaming on Netflix'). Addressed by media_type + tmdb_id or by a pasted themoviedb.org URL.

### When to use

Details of a known movie or show: when it came out, what it is about, who is in it, how it is rated, and whether TMDB shows it as streaming.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-title" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `media_type` | string | No | Required with tmdb_id when no url is given. |
| `tmdb_id` | number | No | TMDB id of the movie or show. |
| `url` | string | No | A themoviedb.org movie or TV URL (https://www.themoviedb.org/movie/220-east-of-eden); alternative to media_type + tmdb_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "backdrop_url": "https://media.themoviedb.org/t/p/w780/u7i1XtbOubq0xwRy2Zbgmox6g9W.jpg",
  "budget_usd": 2,
  "certification": "PG",
  "featured_crew": [
    {
      "jobs": [
        "Director"
      ],
      "name": "Elia Kazan",
      "person_id": 2746,
      "url": "https://www.themoviedb.org/person/2746-elia-kazan"
    }
  ],
  "first_air_date": null,
  "genres": [
    "Drama"
  ],
  "homepage": "https://www.warnerbros.com/movies/east-eden",
  "justwatch_url": "https://www.justwatch.com/us/movie/east-of-eden",
  "keywords": [
    "individual"
  ],
  "last_air_date": null,
  "media_type": "movie",
  "networks": [],
  "number_of_episodes": null,
  "observed_at_ms": 1791923458854,
  "original_language": "English",
  "original_title": null,
  "overview": "In the Salinas Valley in and around World War I, Cal Trask feels he must compete against overwhelming odds with his brother for the love of their father. Cal...",
  "poster_url": "https://media.themoviedb.org/t/p/w500/xv1MZVIop0SQqwLUymgE5eb2LFl.jpg",
  "release_date": "1955-04-10",
  "revenue_usd": 5000000,
  "runtime_minutes": 115,
  "status": "Released",
  "tagline": "Sometimes you can't tell who's good and who's bad! ...",
  "title": "East of Eden",
  "tmdb_id": 220,
  "top_cast": [
    {
      "character": "Cal Trask",
      "name": "James Dean",
      "person_id": 2749,
      "url": "https://www.themoviedb.org/person/2749-james-dean"
    }
  ],
  "type": null,
  "url": "https://www.themoviedb.org/movie/220-east-of-eden",
  "user_score_percent": 75,
  "vote_average": 7.527,
  "vote_count": 842,
  "watch_summary": {
    "label": "Available to Rent or Buy",
    "provider_name": "Google Play Movies",
    "watch_url": "https://www.themoviedb.org/movie/220-east-of-eden/watch"
  },
  "year": 1955
}
```

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-title.json`](../../../catalog/models/tmdb/get-title.json) · Store page: https://www.sandbase.ai/model/tmdb/get-title
