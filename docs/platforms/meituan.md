# Meituan API: 9 endpoints with pricing and code examples

Call 9 Meituan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`meituan/cities`](../models/meituan/cities.md) | List all cities available on Meituan along with their IDs, geographic coordinates, pinyin, and operational status. Accepts an optional… | [$0.006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fcities#inspect) |
| [`meituan/city-areas`](../models/meituan/city-areas.md) | List administrative districts and commercial business areas for a given Meituan city using its numeric city ID. | [$0.006 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fcity-areas#inspect) |
| [`meituan/food-filters`](../models/meituan/food-filters.md) | Look up restaurant and food venue counts for a Meituan city broken down by district, business area, metro line, and station. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Ffood-filters#inspect) |
| [`meituan/must-eat-cities`](../models/meituan/must-eat-cities.md) | List all domestic and international cities featured on the current year's Meituan Must-Eat List along with their city identifiers and… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-eat-cities#inspect) |
| [`meituan/must-eat-list`](../models/meituan/must-eat-list.md) | List all restaurants featured on Meituan's annual Must-Eat List for a designated city using its city ID. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-eat-list#inspect) |
| [`meituan/must-play-cities`](../models/meituan/must-play-cities.md) | List domestic and international cities featured on Meituan's annual Must-Play List of attractions, venues, and destinations. The endpoint… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-play-cities#inspect) |
| [`meituan/must-play-list`](../models/meituan/must-play-list.md) | List all attractions, entertainment venues, and sights featured on the annual Must-Play list for a specified city. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-play-list#inspect) |
| [`meituan/shop-detail`](../models/meituan/shop-detail.md) | Retrieve profile details, locations, operational hours, ratings, vouchers, and active deals for a Meituan shop using its URL or shop ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fshop-detail#inspect) |
| [`meituan/shop-photos`](../models/meituan/shop-photos.md) | List photos from a Meituan merchant album by providing a shop ID or store link. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=meituan%2Fshop-photos#inspect) |

## Quick start

[Preview `meituan/cities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=meituan%2Fcities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meituan/cities"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
