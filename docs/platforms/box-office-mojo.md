# Box Office Mojo API: 10 endpoints with pricing and code examples

Call 10 Box Office Mojo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`boxofficemojo/all-time-grosses`](../models/boxofficemojo/all-time-grosses.md) | scope domestic (default) or worldwide; offset 0, 200, 400... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Fall-time-grosses#inspect) |
| [`boxofficemojo/daily-chart`](../models/boxofficemojo/daily-chart.md) | Pass date as YYYY-MM-DD, or nothing for the most recent day Box Office Mojo reports. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Fdaily-chart#inspect) |
| [`boxofficemojo/release`](../models/boxofficemojo/release.md) | Pass release_id (rl2908456449, from release_group, a chart or title links), a /release/ URL or an old /movies/?id= link, and breakdown… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Frelease#inspect) |
| [`boxofficemojo/release-group`](../models/boxofficemojo/release-group.md) | Pass the film's title as query (plus year when titles repeat) to open its original release, or release_group_id (gr1400852997, from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Frelease-group#inspect) |
| [`boxofficemojo/search`](../models/boxofficemojo/search.md) | Find the IMDb id (tt...) of a film to pass to title. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Fsearch#inspect) |
| [`boxofficemojo/title`](../models/boxofficemojo/title.md) | Pass the film's title as query, such as {"query":"Oppenheimer"}, adding year when several films share the title; no IMDb id is needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Ftitle#inspect) |
| [`boxofficemojo/top-opening-weekends`](../models/boxofficemojo/top-opening-weekends.md) | offset 0, 200, 400... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Ftop-opening-weekends#inspect) |
| [`boxofficemojo/weekend-chart`](../models/boxofficemojo/weekend-chart.md) | Pass year and week (Box Office Mojo's week number, the same key as period_id: 2025 week 45 is November 7-9, 2025), or neither for the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Fweekend-chart#inspect) |
| [`boxofficemojo/worldwide-yearly-chart`](../models/boxofficemojo/worldwide-yearly-chart.md) | Pass year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Fworldwide-yearly-chart#inspect) |
| [`boxofficemojo/yearly-chart`](../models/boxofficemojo/yearly-chart.md) | Pass year, and area (two-letter code) for an international market. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=boxofficemojo%2Fyearly-chart#inspect) |

## Quick start

[Preview `boxofficemojo/all-time-grosses` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=boxofficemojo%2Fall-time-grosses) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "boxofficemojo/all-time-grosses"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
