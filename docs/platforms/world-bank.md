# World Bank API: 11 endpoints with pricing and code examples

Call 11 World Bank endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`world-bank/concept-values`](../models/world-bank/concept-values.md) | Enumerate what a source can be queried by, e.g. | about $0.01 per call |
| [`world-bank/countries`](../models/world-bank/countries.md) | Resolve country codes for `data`, or enumerate the members of a region or income group. | about $0.01 per call |
| [`world-bank/country`](../models/world-bank/country.md) | Confirm a code and read its region, income level and lending type before querying data. | about $0.01 per call |
| [`world-bank/data`](../models/world-bank/data.md) | Fetch the actual numbers once you know the indicator id(s) and country code(s). | about $0.01 per call |
| [`world-bank/indicator`](../models/world-bank/indicator.md) | You have an indicator id and need its definition or its source before calling `data`. | about $0.01 per call |
| [`world-bank/indicators`](../models/world-bank/indicators.md) | Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database. | about $0.01 per call |
| [`world-bank/metadata`](../models/world-bank/metadata.md) | Read the definition, license or methodology notes behind a series, or an economy's statistical profile. | about $0.01 per call |
| [`world-bank/reference`](../models/world-bank/reference.md) | Find valid `topic_id`, `region`, `income_level` or `lending_type` codes. | about $0.01 per call |
| [`world-bank/source-concepts`](../models/world-bank/source-concepts.md) | Before `concept_values` or `source_data` on an unfamiliar source. | about $0.01 per call |
| [`world-bank/source-data`](../models/world-bank/source-data.md) | Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source. | about $0.01 per call |
| [`world-bank/sources`](../models/world-bank/sources.md) | Start here to find the source id of a database (2 WDI, 6 IDS, 15 GEM) or to read its vintage. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/concept-values", "concept": "source_concepts", "source_id": "6"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
