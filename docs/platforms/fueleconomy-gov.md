# FuelEconomy.gov API: 5 endpoints with pricing and code examples

Call 5 FuelEconomy.gov endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fueleconomy/fuel-prices`](../models/fueleconomy/fuel-prices.md) | Context for fuelCost08 / fuelCostA08 on vehicle records. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fueleconomy%2Ffuel-prices#inspect) |
| [`fueleconomy/records-get`](../models/fueleconomy/records-get.md) | Looking up one vehicle whose id came from records_list, search (options level) or a fueleconomy.gov URL (Find.do?action=sbs&id=...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fueleconomy%2Frecords-get#inspect) |
| [`fueleconomy/records-list`](../models/fueleconomy/records-list.md) | Collecting the whole fuel_economy_emissions table or one model year. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fueleconomy%2Frecords-list#inspect) |
| [`fueleconomy/search`](../models/fueleconomy/search.md) | Finding a vehicle id for records_get, or enumerating the years/makes/models the dataset covers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fueleconomy%2Fsearch#inspect) |
| [`fueleconomy/source-status`](../models/fueleconomy/source-status.md) | Before a collection run, to decide whether records_list needs to run again; with fetch_file for the content hash and record count. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fueleconomy%2Fsource-status#inspect) |

## Quick start

[Preview `fueleconomy/fuel-prices` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fueleconomy%2Ffuel-prices) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fueleconomy/fuel-prices"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
