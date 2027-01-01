# Crossref API: 4 endpoints with pricing and code examples

Call 4 Crossref endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`crossref/funders-get`](../models/crossref/funders-get.md) | Look up a research funding organization in the Crossref Funder Registry by numeric ID or 10.13039 DOI to retrieve its official name,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=crossref%2Ffunders-get#inspect) |
| [`crossref/funders-search`](../models/crossref/funders-search.md) | Search the Crossref Funder Registry by organization name or acronym (for example National Institutes of Health or Wellcome Trust) to… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=crossref%2Ffunders-search#inspect) |
| [`crossref/works-get`](../models/crossref/works-get.md) | Verify a DOI and retrieve its canonical Crossref bibliographic metadata, authors, journal/container, references, funding awards, license… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=crossref%2Fworks-get#inspect) |
| [`crossref/works-search`](../models/crossref/works-search.md) | Search ~180M Crossref DOIs by bibliographic query, title, or author with filters for work type, publication year range, funding… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=crossref%2Fworks-search#inspect) |

## Quick start

[Preview `crossref/funders-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=crossref%2Ffunders-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crossref/funders-get", "funder_id": "100000002"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
