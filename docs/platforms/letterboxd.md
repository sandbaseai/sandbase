# Letterboxd API: 9 endpoints with pricing and code examples

Call 9 Letterboxd endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`letterboxd/browse-films`](../models/letterboxd/browse-films.md) | Discover films and collect many average ratings without a fixed URL list. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Fbrowse-films#inspect) |
| [`letterboxd/film`](../models/letterboxd/film.md) | Pass a Letterboxd film URL or boxd.it link (`url`), a slug (`slug`), a boxd.it id (`lid`), a TMDB id (`tmdb_id`) or an IMDb id… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Ffilm#inspect) |
| [`letterboxd/film-ratings`](../models/letterboxd/film-ratings.md) | Pass `film` as a slug (parasite-2019), a Letterboxd film URL or a boxd.it link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Ffilm-ratings#inspect) |
| [`letterboxd/list-entries`](../models/letterboxd/list-entries.md) | Pass a list `url` (as returned by lists[].url, /detail/ and /page/n/ suffixes tolerated) or `owner` + `slug`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Flist-entries#inspect) |
| [`letterboxd/lists`](../models/letterboxd/lists.md) | Which curated lists a film appears in: pass `film` (slug, Letterboxd URL or boxd.it link), `tmdb_id` or `imdb_id`, pick a `sort` and page… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Flists#inspect) |
| [`letterboxd/ratings-bulk`](../models/letterboxd/ratings-bulk.md) | Bulk extraction of Letterboxd average ratings from a list of film URLs, boxd.it links or slugs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Fratings-bulk#inspect) |
| [`letterboxd/review-comments`](../models/letterboxd/review-comments.md) | Pass `review_id` (the viewing id returned by reviews) or the review page `url` (https://letterboxd.com/<member>/film/<slug>/). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Freview-comments#inspect) |
| [`letterboxd/reviews`](../models/letterboxd/reviews.md) | What members think of a film, beyond the average: pass `film` (slug, Letterboxd URL or boxd.it link), `tmdb_id` or `imdb_id`, pick a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Freviews#inspect) |
| [`letterboxd/search-films`](../models/letterboxd/search-films.md) | Find the Letterboxd slug or URL for a title before calling film, film_ratings or ratings_bulk. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=letterboxd%2Fsearch-films#inspect) |

## Quick start

[Preview `letterboxd/browse-films` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=letterboxd%2Fbrowse-films) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "letterboxd/browse-films"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
