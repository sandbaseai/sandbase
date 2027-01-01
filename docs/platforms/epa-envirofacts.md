# EPA Envirofacts API: 5 endpoints with pricing and code examples

Call 5 EPA Envirofacts endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-epa/facility-registry-frs-facility`](../models/data-epa/facility-registry-frs-facility.md) | To cross-walk one plant between EPA programs: from a TRI facility id to its GHGRP facility id or back, from a registry id to everything… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-epa%2Ffacility-registry-frs-facility#inspect) |
| [`data-epa/greenhouse-gas-emissions-ghg-emissions`](../models/data-epa/greenhouse-gas-emissions-ghg-emissions.md) | For a facility's greenhouse gas emissions over time: "Kraton Belpre's CO2e emissions from 2015 to 2023", "how much methane did the Lima… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-epa%2Fgreenhouse-gas-emissions-ghg-emissions#inspect) |
| [`data-epa/greenhouse-gas-emissions-search-ghg-facilities`](../models/data-epa/greenhouse-gas-emissions-search-ghg-facilities.md) | To find a company's or an area's large greenhouse gas emitters and suppliers with their GHGRP ids: "Cleveland-Cliffs facilities reporting… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-epa%2Fgreenhouse-gas-emissions-search-ghg-facilities#inspect) |
| [`data-epa/toxic-releases-search-tri-facilities`](../models/data-epa/toxic-releases-search-tri-facilities.md) | To find a manufacturer's or an area's TRI-reporting plants with their TRI facility ids and FRS registry ids: "Honda's plants in Ohio",… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-epa%2Ftoxic-releases-search-tri-facilities#inspect) |
| [`data-epa/toxic-releases-tri-releases`](../models/data-epa/toxic-releases-tri-releases.md) | For what a known TRI facility released, chemical by chemical and year by year: "toluene emissions at Honda's Marysville plant 2020 to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-epa%2Ftoxic-releases-tri-releases#inspect) |

## Quick start

[Preview `data-epa/facility-registry-frs-facility` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-epa%2Ffacility-registry-frs-facility) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-epa/facility-registry-frs-facility", "registry_id": "110030900997"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
