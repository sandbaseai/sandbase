# World Bank API: 15 endpoints with pricing and code examples

Call 15 World Bank endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`world-bank/concept-values`](../models/world-bank/concept-values.md) | Get valid dimension values, including series codes and time periods, for any World Bank database using its source database ID and concept… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fconcept-values#inspect) |
| [`world-bank/countries`](../models/world-bank/countries.md) | Resolve country codes for `data`, or enumerate the members of a region or income group. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fcountries#inspect) |
| [`world-bank/country`](../models/world-bank/country.md) | Confirm a code and read its region, income level and lending type before querying data. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fcountry#inspect) |
| [`world-bank/data`](../models/world-bank/data.md) | Fetch the actual numbers once you know the indicator id(s) and country code(s). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fdata#inspect) |
| [`world-bank/indicator`](../models/world-bank/indicator.md) | You have an indicator id and need its definition or its source before calling `data`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Findicator#inspect) |
| [`world-bank/indicators`](../models/world-bank/indicators.md) | Discover indicator ids for `indicator` and `data`; browse a topic (see `reference` kind topic) or a database. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Findicators#inspect) |
| [`world-bank/metadata`](../models/world-bank/metadata.md) | Read the definition, license or methodology notes behind a series, or an economy's statistical profile. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fmetadata#inspect) |
| [`world-bank/reference`](../models/world-bank/reference.md) | Find valid `topic_id`, `region`, `income_level` or `lending_type` codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Freference#inspect) |
| [`world-bank/source-concepts`](../models/world-bank/source-concepts.md) | Before `concept_values` or `source_data` on an unfamiliar source. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fsource-concepts#inspect) |
| [`world-bank/source-data`](../models/world-bank/source-data.md) | Use for IDS (source 6) series, or when you want the dimension-keyed form of a series from any source. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fsource-data#inspect) |
| [`world-bank/sources`](../models/world-bank/sources.md) | Start here to find the source id of a database (2 WDI, 6 IDS, 15 GEM) or to read its vintage. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=world-bank%2Fsources#inspect) |
| [`worldbank/get-project`](../models/worldbank/get-project.md) | Looking up full commitment, borrower, implementing agency, approval date, and status for a known World Bank project ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=worldbank%2Fget-project#inspect) |
| [`worldbank/search-documents`](../models/worldbank/search-documents.md) | Finding World Bank economic research, policy reports, country diagnostics, and downloadable PDF documents. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=worldbank%2Fsearch-documents#inspect) |
| [`worldbank/search-news`](../models/worldbank/search-news.md) | Monitoring World Bank announcements, funding press releases, and policy news. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=worldbank%2Fsearch-news#inspect) |
| [`worldbank/search-projects`](../models/worldbank/search-projects.md) | Finding World Bank loans, grants, and infrastructure/energy/climate projects by topic, country, or status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=worldbank%2Fsearch-projects#inspect) |

## Quick start

[Preview `world-bank/concept-values` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=world-bank%2Fconcept-values) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/concept-values", "concept": "series", "source_id": "6"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
