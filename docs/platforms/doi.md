# DOI API: 7 endpoints with pricing and code examples

Call 7 DOI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`doi/metadata`](../models/doi/metadata.md) | You need the title, authors, venue, year or a citation for a DOI, or the full CSL/DataCite record. | about $0.01 per call |
| [`doi/monthly-statistics`](../models/doi/monthly-statistics.md) | Chart DOI system growth or resolution volume over time. | about $0.01 per call |
| [`doi/prefix`](../models/doi/prefix.md) | Learn which agency and which metadata endpoint serve every DOI under a prefix. | about $0.01 per call |
| [`doi/registration-agencies`](../models/doi/registration-agencies.md) | List the agencies that issue DOIs and where to find them. | about $0.01 per call |
| [`doi/registration-agency`](../models/doi/registration-agency.md) | Triage a list of DOIs before fetching metadata: which are real, and which agency's metadata service will answer. | about $0.01 per call |
| [`doi/resolution-statistics`](../models/doi/resolution-statistics.md) | Size the DOI system or see where resolutions come from. | about $0.01 per call |
| [`doi/resolve`](../models/doi/resolve.md) | You hold a DOI (or a doi.org link) and want its canonical landing URL, its registration agency and the raw handle record. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/metadata", "doi": "10.1038/nature12373"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
