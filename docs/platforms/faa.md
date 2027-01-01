# FAA API: 11 endpoints with pricing and code examples

Call 11 FAA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`faa/aircraft`](../models/faa/aircraft.md) | Look up who owns a US-registered aircraft or what a tail number is. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Faircraft#inspect) |
| [`faa/aircraft-documents`](../models/faa/aircraft-documents.md) | Check recorded liens, security agreements or bills of sale on an aircraft. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Faircraft-documents#inspect) |
| [`faa/aircraft-search`](../models/faa/aircraft-search.md) | Find the tail numbers an operator owns or every aircraft with a given serial number, then call `aircraft` for the detail record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Faircraft-search#inspect) |
| [`faa/airport-delays`](../models/faa/airport-delays.md) | Check whether an airport has an active delay program or closure right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Fairport-delays#inspect) |
| [`faa/airworthiness-directive`](../models/faa/airworthiness-directive.md) | Read the details of an airworthiness directive (or any DRS document) found with `airworthiness_directive_search`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Fairworthiness-directive#inspect) |
| [`faa/airworthiness-directive-search`](../models/faa/airworthiness-directive-search.md) | Find the ADs and related documents for an aircraft make or model, a part or a topic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Fairworthiness-directive-search#inspect) |
| [`faa/dealer-search`](../models/faa/dealer-search.md) | Find whether a company holds (or held) an FAA dealer aircraft registration certificate. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Fdealer-search#inspect) |
| [`faa/make-model-lookup`](../models/faa/make-model-lookup.md) | Fleet-size questions (`how many SR22s are registered in Florida?`), or to find the canonical registry manufacturer/model spelling and MMS… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Fmake-model-lookup#inspect) |
| [`faa/n-number-availability`](../models/faa/n-number-availability.md) | Pick a tail number for a new registration or reservation, or check which numbers in a vanity pattern are free. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Fn-number-availability#inspect) |
| [`faa/tfr-detail`](../models/faa/tfr-detail.md) | Pull FAA Temporary Flight Restriction details by NOTAM ID. Retrieve full text, effective times, controlling facilities, altitudes, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Ftfr-detail#inspect) |
| [`faa/tfr-list`](../models/faa/tfr-list.md) | List active FAA temporary flight restrictions and NOTAM numbers. Filter by geographic coordinates, radius, state code, or restriction type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=faa%2Ftfr-list#inspect) |

## Quick start

[Preview `faa/aircraft` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=faa%2Faircraft) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "faa/aircraft", "n_number": "N637JB"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
