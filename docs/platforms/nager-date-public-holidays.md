# Nager.Date Public Holidays API: 4 endpoints with pricing and code examples

Call 4 Nager.Date Public Holidays endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nager-at/available-countries`](../models/nager-at/available-countries.md) | Use to check whether a country is supported and obtain its 2-letter ISO code. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nager-at%2Favailable-countries#inspect) |
| [`nager-at/country-info`](../models/nager-at/country-info.md) | Use to look up official country metadata and neighboring countries. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nager-at%2Fcountry-info#inspect) |
| [`nager-at/long-weekends`](../models/nager-at/long-weekends.md) | Use to plan travel or schedules around multi-day holiday weekends in a country. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nager-at%2Flong-weekends#inspect) |
| [`nager-at/public-holidays`](../models/nager-at/public-holidays.md) | Use to get all national and regional public holidays for a country in a specific year. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nager-at%2Fpublic-holidays#inspect) |

## Quick start

[Preview `nager-at/available-countries` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nager-at%2Favailable-countries) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nager-at/available-countries"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
