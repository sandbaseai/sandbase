# HAL Open Archive API: 4 endpoints with pricing and code examples

Call 4 HAL Open Archive endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hal-science/get-document`](../models/hal-science/get-document.md) | Use when you have a HAL identifier (such as hal-03950000) or a hal.science document URL and need its complete metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hal-science%2Fget-document#inspect) |
| [`hal-science/search-authors`](../models/hal-science/search-authors.md) | Use when resolving researcher names, idHAL handles, or ORCID IDs in HAL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hal-science%2Fsearch-authors#inspect) |
| [`hal-science/search-documents`](../models/hal-science/search-documents.md) | Use when searching HAL (hal.science) for academic articles, preprints, conference papers, theses, or open-access French and international… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hal-science%2Fsearch-documents#inspect) |
| [`hal-science/search-structures`](../models/hal-science/search-structures.md) | Use when looking up research organizations, French/international labs, acronyms, or ROR IDs in HAL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=hal-science%2Fsearch-structures#inspect) |

## Quick start

[Preview `hal-science/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hal-science%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hal-science/get-document", "hal_id": "hal-03950000"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
