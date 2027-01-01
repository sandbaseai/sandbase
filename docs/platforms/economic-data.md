# Economic Data API: 9 endpoints with pricing and code examples

Call 9 Economic Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`economic-data/country-snapshot`](../models/economic-data/country-snapshot.md) | Look up national economic indicators including GDP, CPI inflation, unemployment rates, and USD exchange rates for a specific country code. | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fcountry-snapshot#inspect) |
| [`economic-data/currencies`](../models/economic-data/currencies.md) | List supported fiat currencies, cryptocurrencies, and precious metals alongside their available historical date ranges based on optional… | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fcurrencies#inspect) |
| [`economic-data/eu-dataset`](../models/economic-data/eu-dataset.md) | Retrieve country-level statistical figures from a Eurostat dataset table across specified countries and time periods. Filter observations… | [$0.12 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Feu-dataset#inspect) |
| [`economic-data/eu-inflation`](../models/economic-data/eu-inflation.md) | Retrieve monthly Harmonised Index of Consumer Prices (HICP) inflation rates across European countries and aggregates by country code,… | [$0.027583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Feu-inflation#inspect) |
| [`economic-data/us-cash-balance`](../models/economic-data/us-cash-balance.md) | Get daily cash account statements from the US Treasury, including opening balances, closing balances, deposits, and withdrawals. | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-cash-balance#inspect) |
| [`economic-data/us-debt`](../models/economic-data/us-debt.md) | Get daily US federal debt totals and breakdowns by business day since April 1993. Filter records using optional start and end date… | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-debt#inspect) |
| [`economic-data/us-debt-auctions`](../models/economic-data/us-debt-auctions.md) | List US Treasury auction results including security terms, issue dates, maturity dates, and coupon rates, with optional filters for… | [$0.015354 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-debt-auctions#inspect) |
| [`economic-data/us-debt-interest-rates`](../models/economic-data/us-debt-interest-rates.md) | List average monthly interest rates on outstanding US Treasury securities filtered by security type and start date. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-debt-interest-rates#inspect) |
| [`economic-data/us-treasury-exchange-rates`](../models/economic-data/us-treasury-exchange-rates.md) | Look up quarterly exchange rates reported by the US Treasury by country, currency name, or start date. | [$0.016791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-treasury-exchange-rates#inspect) |

## Quick start

[Preview `economic-data/country-snapshot` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=economic-data%2Fcountry-snapshot) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/country-snapshot", "country": "CN"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
