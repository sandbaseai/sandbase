# Ballotpedia API: 6 endpoints with pricing and code examples

Call 6 Ballotpedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ballotpedia/ballot-measure-details`](../models/ballotpedia/ballot-measure-details.md) | After ballot_for_date or districts_for_coordinate, with a ballot measure id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ballotpedia%2Fballot-measure-details#inspect) |
| [`ballotpedia/districts-for-coordinate`](../models/ballotpedia/districts-for-coordinate.md) | Coordinate to district identifiers and date-specific boundaries. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ballotpedia%2Fdistricts-for-coordinate#inspect) |
| [`ballotpedia/geocode-address`](../models/ballotpedia/geocode-address.md) | Start here when you have an address; every other function takes a coordinate or an id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ballotpedia%2Fgeocode-address#inspect) |
| [`ballotpedia/latest`](../models/ballotpedia/latest.md) | Polling Ballotpedia for new election coverage around the 2026 midterms: results reports, battleground and race analysis, ballot measure… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ballotpedia%2Flatest#inspect) |
| [`ballotpedia/officeholders-for-coordinate`](../models/ballotpedia/officeholders-for-coordinate.md) | Who represents this location right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ballotpedia%2Fofficeholders-for-coordinate#inspect) |
| [`ballotpedia/statewide-races`](../models/ballotpedia/statewide-races.md) | Questions like 'who is running for governor of New Hampshire', 'who is the Democratic nominee for NH governor', 'which candidates are on… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ballotpedia%2Fstatewide-races#inspect) |

## Quick start

[Preview `ballotpedia/ballot-measure-details` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ballotpedia%2Fballot-measure-details) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/ballot-measure-details", "ballot_measure_id": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
