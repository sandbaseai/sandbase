# Dianping API: 10 endpoints with pricing and code examples

Call 10 Dianping endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dianping/hot-rank-areas`](../models/dianping/hot-rank-areas.md) | List geographic districts and neighborhoods available for a specific Dianping hot ranking using its ranking key. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fhot-rank-areas#inspect) |
| [`dianping/hot-rank-list`](../models/dianping/hot-rank-list.md) | List ranked venues from a Dianping category hot ranking leaderboard using a ranking key or shared link. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fhot-rank-list#inspect) |
| [`dianping/must-eat-cities`](../models/dianping/must-eat-cities.md) | List domestic and international cities featured on Dianping's Must-Eat List (必吃榜) for a selected year. Accepts an optional list year and… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-eat-cities#inspect) |
| [`dianping/must-eat-list`](../models/dianping/must-eat-list.md) | List all restaurants featured on the Dianping Must-Eat List for a specified city and year. Requires a city identifier and accepts an… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-eat-list#inspect) |
| [`dianping/must-play-cities`](../models/dianping/must-play-cities.md) | List destination cities included in Dianping's Must-Play List along with their city identifiers and featured venue counts. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-play-cities#inspect) |
| [`dianping/must-play-list`](../models/dianping/must-play-list.md) | Get the complete Dianping Must-Play List for a target city and year, including venue ratings, categories, neighborhoods, average prices,… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-play-list#inspect) |
| [`dianping/must-stay-cities`](../models/dianping/must-stay-cities.md) | List all cities featured on Dianping's Must-Stay hotel list along with city identifiers, hotel counts, and platform rankings. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-stay-cities#inspect) |
| [`dianping/must-stay-list`](../models/dianping/must-stay-list.md) | Retrieve the complete Must-Stay List of hotels for a specified city on Dianping using its city ID. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-stay-list#inspect) |
| [`dianping/note-detail`](../models/dianping/note-detail.md) | Get detailed data for a specific Dianping exploration note using its numeric ID or discovery URL. Returns note content, author profiles,… | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fnote-detail#inspect) |
| [`dianping/shop-detail`](../models/dianping/shop-detail.md) | Retrieve comprehensive shop profile data, ratings, business hours, and popular dishes from Dianping using a shop URL or identifier. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dianping%2Fshop-detail#inspect) |

## Quick start

[Preview `dianping/hot-rank-areas` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dianping%2Fhot-rank-areas) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dianping/hot-rank-areas", "rank_key": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
