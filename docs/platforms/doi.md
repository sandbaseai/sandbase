# DOI API: 7 endpoints with pricing and code examples

Call 7 DOI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`doi/metadata`](../models/doi/metadata.md) | You need the title, authors, venue, year or a citation for a DOI, or the full CSL/DataCite record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fmetadata#inspect) |
| [`doi/monthly-statistics`](../models/doi/monthly-statistics.md) | Chart DOI system growth or resolution volume over time. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fmonthly-statistics#inspect) |
| [`doi/prefix`](../models/doi/prefix.md) | Learn which agency and which metadata endpoint serve every DOI under a prefix. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fprefix#inspect) |
| [`doi/registration-agencies`](../models/doi/registration-agencies.md) | List the agencies that issue DOIs and where to find them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fregistration-agencies#inspect) |
| [`doi/registration-agency`](../models/doi/registration-agency.md) | Triage a list of DOIs before fetching metadata: which are real, and which agency's metadata service will answer. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fregistration-agency#inspect) |
| [`doi/resolution-statistics`](../models/doi/resolution-statistics.md) | Size the DOI system or see where resolutions come from. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fresolution-statistics#inspect) |
| [`doi/resolve`](../models/doi/resolve.md) | You hold a DOI (or a doi.org link) and want its canonical landing URL, its registration agency and the raw handle record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=doi%2Fresolve#inspect) |

## Quick start

[Preview `doi/metadata` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=doi%2Fmetadata) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/metadata", "doi": "10.1038/nature12373"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
