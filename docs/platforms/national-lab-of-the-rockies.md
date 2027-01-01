# National Lab of the Rockies API: 4 endpoints with pricing and code examples

Call 4 National Lab of the Rockies endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nlr/list-news`](../models/nlr/list-news.md) | Tracking recent National Laboratory of the Rockies (NLR / NREL) research announcements and news stories. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlr%2Flist-news#inspect) |
| [`nlr/list-publications`](../models/nlr/list-publications.md) | Listing recent NLR / NREL technical reports and downloadable PDFs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlr%2Flist-publications#inspect) |
| [`nlr/search-alt-fuel-stations`](../models/nlr/search-alt-fuel-stations.md) | Searching US EV charging, CNG, hydrogen, E85, or biodiesel stations from NLR's AFDC open data API. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlr%2Fsearch-alt-fuel-stations#inspect) |
| [`nlr/search-site`](../models/nlr/search-site.md) | Searching National Laboratory of the Rockies (NLR / NREL) research, solar/wind/geothermal reports, and energy data pages. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlr%2Fsearch-site#inspect) |

## Quick start

[Preview `nlr/list-news` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nlr%2Flist-news) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nlr/list-news"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
