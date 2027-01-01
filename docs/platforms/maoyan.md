# Maoyan API: 16 endpoints with pricing and code examples

Call 16 Maoyan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Maoyan in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Maoyan%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`maoyan/box-office-daily`](../models/maoyan/box-office-daily.md) | List the daily mainland China theatrical box office rankings, revenue shares, and market totals for a specified date. Accepts a date… | [$0.159583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fbox-office-daily#inspect) |
| [`maoyan/box-office-realtime`](../models/maoyan/box-office-realtime.md) | Get current real-time mainland China theatrical box office charts and market totals from Maoyan Pro. | [$0.111584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fbox-office-realtime#inspect) |
| [`maoyan/cinema-detail`](../models/maoyan/cinema-detail.md) | Look up showtimes, ticket rates, movie schedules, and snack deals for a specified Maoyan cinema. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fcinema-detail#inspect) |
| [`maoyan/cinema-filters`](../models/maoyan/cinema-filters.md) | Retrieve cinema filter options for a specified city, including brands, administrative districts, subway stations, hall formats, and… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fcinema-filters#inspect) |
| [`maoyan/cinemas`](../models/maoyan/cinemas.md) | List cinemas in a specific city with ticketing policies, minimum prices, and location details using a city ID. Filter results by brand,… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fcinemas#inspect) |
| [`maoyan/cities`](../models/maoyan/cities.md) | List all cities with cinema listings on Maoyan ordered by popularity, with an optional result limit. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fcities#inspect) |
| [`maoyan/coming-soon`](../models/maoyan/coming-soon.md) | List all upcoming movies scheduled for release in a specific city on Maoyan, ordered by release date. | [$0.304791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fcoming-soon#inspect) |
| [`maoyan/comments`](../models/maoyan/comments.md) | List short reviews and ratings for a film on Maoyan using a movie identifier or film URL. Filter by latest entries or top reviews. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fcomments#inspect) |
| [`maoyan/most-expected`](../models/maoyan/most-expected.md) | List upcoming theatrical releases ranked by user wish counts for a specified city on Maoyan. | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fmost-expected#inspect) |
| [`maoyan/movie-box-office`](../models/maoyan/movie-box-office.md) | Get daily mainland China box office revenue and performance figures for a movie using its Maoyan ID or web link. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-box-office#inspect) |
| [`maoyan/movie-cinema-filters`](../models/maoyan/movie-cinema-filters.md) | Get available cinema search filters for a specific film in a selected city and date. It returns counts and identifiers for cinema brands,… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-cinema-filters#inspect) |
| [`maoyan/movie-cinemas`](../models/maoyan/movie-cinemas.md) | List cinemas screening a specific film within a selected city for a given date. Filter by format, hall type, brand, district, and metro… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-cinemas#inspect) |
| [`maoyan/movie-detail`](../models/maoyan/movie-detail.md) | Get detailed metadata, ratings, cast lists, and box office performance for a specific film on Maoyan using its identifier or web URL. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-detail#inspect) |
| [`maoyan/now-showing`](../models/maoyan/now-showing.md) | List movies currently screening, on presale, or in preview screenings in a given city using its Maoyan city identifier. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fnow-showing#inspect) |
| [`maoyan/search`](../models/maoyan/search.md) | Search Maoyan for movies, series, and shows matching a title keyword. Returns titles, ratings, cast, directors, release dates, and… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fsearch#inspect) |
| [`maoyan/show-dates`](../models/maoyan/show-dates.md) | List upcoming showtime dates for a specific film in a selected city using Maoyan movie and city identifiers. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=maoyan%2Fshow-dates#inspect) |

## Quick start

[Preview `maoyan/box-office-daily` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=maoyan%2Fbox-office-daily) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/box-office-daily", "date": "2026-12-15"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
