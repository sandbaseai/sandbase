# The Numbers API: 6 endpoints with pricing and code examples

Call 6 The Numbers endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`the-numbers/box-office-chart`](../models/the-numbers/box-office-chart.md) | Questions about what topped the box office on a date or weekend. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=the-numbers%2Fbox-office-chart#inspect) |
| [`the-numbers/get-franchise`](../models/the-numbers/get-franchise.md) | Compare the films of a series (Avatar, Star Wars, Marvel Cinematic Universe). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=the-numbers%2Fget-franchise#inspect) |
| [`the-numbers/get-movie`](../models/the-numbers/get-movie.md) | You have a movie slug (from search_movies, a chart or a top list) or a the-numbers.com movie URL and want its money: grosses, budget, disc… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=the-numbers%2Fget-movie#inspect) |
| [`the-numbers/release-schedule`](../models/the-numbers/release-schedule.md) | What opens in theaters this weekend or this month, or what was released in a given year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=the-numbers%2Frelease-schedule#inspect) |
| [`the-numbers/search-movies`](../models/the-numbers/search-movies.md) | Start here when you have a title, not a slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=the-numbers%2Fsearch-movies#inspect) |
| [`the-numbers/top-movies`](../models/the-numbers/top-movies.md) | Highest-grossing movies of all time or of a year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=the-numbers%2Ftop-movies#inspect) |

## Quick start

[Preview `the-numbers/box-office-chart` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=the-numbers%2Fbox-office-chart) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "the-numbers/box-office-chart"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
