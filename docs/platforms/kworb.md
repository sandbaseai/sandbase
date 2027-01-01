# Kworb API: 5 endpoints with pricing and code examples

Call 5 Kworb endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kworb/charts-overview`](../models/kworb/charts-overview.md) | Discovery: which countries and services have a chart, what code to pass to service_country_chart or spotify_country_chart, and today's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kworb%2Fcharts-overview#inspect) |
| [`kworb/service-country-chart`](../models/kworb/service-country-chart.md) | Non-Spotify chart ranks for a market. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kworb%2Fservice-country-chart#inspect) |
| [`kworb/spotify-artist-songs`](../models/kworb/spotify-artist-songs.md) | Artist-level stream totals and the list of an artist's tracks with ids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kworb%2Fspotify-artist-songs#inspect) |
| [`kworb/spotify-country-chart`](../models/kworb/spotify-country-chart.md) | Start here for chart ranks and artists in a market. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kworb%2Fspotify-country-chart#inspect) |
| [`kworb/spotify-track-history`](../models/kworb/spotify-track-history.md) | Answer 'how did this track chart in country X between two dates'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kworb%2Fspotify-track-history#inspect) |

## Quick start

[Preview `kworb/charts-overview` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kworb%2Fcharts-overview) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kworb/charts-overview"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
