# Ballotpedia API: 6 endpoints with pricing and code examples

Call 6 Ballotpedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ballotpedia/ballot-measure-details`](../models/ballotpedia/ballot-measure-details.md) | After ballot_for_date or districts_for_coordinate, with a ballot measure id. | about $0.01 per call |
| [`ballotpedia/districts-for-coordinate`](../models/ballotpedia/districts-for-coordinate.md) | Coordinate to district identifiers and date-specific boundaries. | about $0.01 per call |
| [`ballotpedia/geocode-address`](../models/ballotpedia/geocode-address.md) | Start here when you have an address; every other function takes a coordinate or an id. | about $0.01 per call |
| [`ballotpedia/latest`](../models/ballotpedia/latest.md) | Polling Ballotpedia for new election coverage around the 2026 midterms: results reports, battleground and race analysis, ballot measure… | about $0.002 per call |
| [`ballotpedia/officeholders-for-coordinate`](../models/ballotpedia/officeholders-for-coordinate.md) | Who represents this location right now. | about $0.01 per call |
| [`ballotpedia/statewide-races`](../models/ballotpedia/statewide-races.md) | Questions like 'who is running for governor of New Hampshire', 'who is the Democratic nominee for NH governor', 'which candidates are on… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/ballot-measure-details", "ballot_measure_id": 10}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
