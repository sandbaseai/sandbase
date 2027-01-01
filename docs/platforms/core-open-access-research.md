# CORE Open Access Research API: 4 endpoints with pricing and code examples

Call 4 CORE Open Access Research endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`core-ac-uk/get-data-provider`](../models/core-ac-uk/get-data-provider.md) | Use when looking up details and OAI-PMH endpoint information for a known CORE data provider ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=core-ac-uk%2Fget-data-provider#inspect) |
| [`core-ac-uk/get-work`](../models/core-ac-uk/get-work.md) | Use when you have a CORE work ID or core.ac.uk/works/<id> URL and need full bibliographic metadata and download links. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=core-ac-uk%2Fget-work#inspect) |
| [`core-ac-uk/search-data-providers`](../models/core-ac-uk/search-data-providers.md) | Use when finding institutional repositories, OAI-PMH endpoints, or data provider IDs in CORE. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=core-ac-uk%2Fsearch-data-providers#inspect) |
| [`core-ac-uk/search-works`](../models/core-ac-uk/search-works.md) | Use when searching CORE (core.ac.uk) for open-access scholarly articles, PDFs, DOIs, or citation metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=core-ac-uk%2Fsearch-works#inspect) |

## Quick start

[Preview `core-ac-uk/get-data-provider` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=core-ac-uk%2Fget-data-provider) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "core-ac-uk/get-data-provider", "provider_id": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
