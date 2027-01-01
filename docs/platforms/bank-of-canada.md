# Bank of Canada API: 8 endpoints with pricing and code examples

Call 8 Bank of Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bankofcanada-ca/bond-yields`](../models/bankofcanada-ca/bond-yields.md) | Pull Canadian benchmark bond yields across maturities. Filter government yield curves by date, date ranges, recent observation counts, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Fbond-yields#inspect) |
| [`bankofcanada-ca/describe-series`](../models/bankofcanada-ca/describe-series.md) | Checking what a Valet series measures and its unit, or listing the series inside a group, before fetching observations. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Fdescribe-series#inspect) |
| [`bankofcanada-ca/fx-rates`](../models/bankofcanada-ca/fx-rates.md) | Get daily average foreign exchange rates relative to the Canadian dollar. Query by currency codes, single date, date range, or recent… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Ffx-rates#inspect) |
| [`bankofcanada-ca/news`](../models/bankofcanada-ca/news.md) | Recent Bank of Canada news or publications, a press release list, upcoming speeches and events, or paging back through the archive. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Fnews#inspect) |
| [`bankofcanada-ca/observations`](../models/bankofcanada-ca/observations.md) | Any Bank of Canada statistic not covered by policy_rate, fx_rates or bond_yields, or a Valet observations URL someone pasted; find names… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Fobservations#inspect) |
| [`bankofcanada-ca/policy-rate`](../models/bankofcanada-ca/policy-rate.md) | Pull Bank of Canada target overnight policy rates, rate adjustment history, and announced rate decisions by optional date and start date… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Fpolicy-rate#inspect) |
| [`bankofcanada-ca/rate-announcements`](../models/bankofcanada-ca/rate-announcements.md) | Pull Bank of Canada interest rate announcements, target overnight rates, basis point shifts, and press summaries with an optional record… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Frate-announcements#inspect) |
| [`bankofcanada-ca/search-series`](../models/bankofcanada-ca/search-series.md) | Search the Bank of Canada Valet catalogue by keyword. Retrieve series identifiers, descriptions, and observation endpoints filtered by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bankofcanada-ca%2Fsearch-series#inspect) |

## Quick start

[Preview `bankofcanada-ca/bond-yields` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bankofcanada-ca%2Fbond-yields) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bankofcanada-ca/bond-yields"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
