# Academic Data API: 6 endpoints with pricing and code examples

Call 6 Academic Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`academic-data/citation-counts`](../models/academic-data/citation-counts.md) | Look up citation and reference counts for an academic work across multiple scholarly indexes using its DOI. | [$0.002396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=academic-data%2Fcitation-counts#inspect) |
| [`academic-data/data-repositories`](../models/academic-data/data-repositories.md) | List and search research data repositories by keyword across repository names and registered domains. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=academic-data%2Fdata-repositories#inspect) |
| [`academic-data/journals`](../models/academic-data/journals.md) | Search academic journals by title keywords to retrieve ISSN numbers, issuing organizations, and DOI counts. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=academic-data%2Fjournals#inspect) |
| [`academic-data/publishers`](../models/academic-data/publishers.md) | Search scholarly organizations and presses that register DOIs by name. Returns organization names, locations, assigned DOI prefixes, and… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=academic-data%2Fpublishers#inspect) |
| [`academic-data/research-trends`](../models/academic-data/research-trends.md) | Get aggregated research volume counts grouped by year, document type, issuing organization, journal, and funder based on query filters. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=academic-data%2Fresearch-trends#inspect) |
| [`academic-data/retractions`](../models/academic-data/retractions.md) | List retracted academic papers and retraction notices filtered by keyword or retraction recording dates. | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=academic-data%2Fretractions#inspect) |

## Quick start

[Preview `academic-data/citation-counts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=academic-data%2Fcitation-counts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "academic-data/citation-counts", "doi": "10.1038/nature14539"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
