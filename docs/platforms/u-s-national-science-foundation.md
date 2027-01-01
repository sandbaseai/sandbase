# U.S. National Science Foundation API: 6 endpoints with pricing and code examples

Call 6 U.S. National Science Foundation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nsf/awards-get`](../models/nsf/awards-get.md) | Pull NSF award details by award ID or URL, including project abstracts, obligated funding amounts, investigator profiles, and project… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nsf%2Fawards-get#inspect) |
| [`nsf/awards-list`](../models/nsf/awards-list.md) | Collect every award with an award date in a given month. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nsf%2Fawards-list#inspect) |
| [`nsf/awards-search`](../models/nsf/awards-search.md) | Search US NSF grant records by keyword, investigator, state, or CFDA number. Get funding amounts, abstracts, and institutional recipient… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nsf%2Fawards-search#inspect) |
| [`nsf/opportunities-get`](../models/nsf/opportunities-get.md) | Get metadata, deadlines, and solicitation eligibility requirements for a single NSF funding opportunity using its slug or URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nsf%2Fopportunities-get#inspect) |
| [`nsf/opportunities-list`](../models/nsf/opportunities-list.md) | Collect every current program and DCL with deadlines, limits and award information. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nsf%2Fopportunities-list#inspect) |
| [`nsf/source-status`](../models/nsf/source-status.md) | Before a full awards_list or opportunities_list crawl, to see whether the publication moved. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nsf%2Fsource-status#inspect) |

## Quick start

[Preview `nsf/awards-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nsf%2Fawards-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nsf/awards-get", "id": "2624343"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
