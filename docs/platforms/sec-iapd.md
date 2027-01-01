# SEC IAPD API: 6 endpoints with pricing and code examples

Call 6 SEC IAPD endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`adviserinfo-sec/get-firm`](../models/adviserinfo-sec/get-firm.md) | You have a firm CRD (from `search_firms`, an individual's employments, or a pasted summary URL) and need its registration record and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adviserinfo-sec%2Fget-firm#inspect) |
| [`adviserinfo-sec/get-individual`](../models/adviserinfo-sec/get-individual.md) | You have an individual CRD (from `search_individuals` or a pasted summary URL) and need the full record including disclosures. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adviserinfo-sec%2Fget-individual#inspect) |
| [`adviserinfo-sec/list-data-files`](../models/adviserinfo-sec/list-data-files.md) | Find the download URL of a bulk Form ADV data file or the latest compilation feed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adviserinfo-sec%2Flist-data-files#inspect) |
| [`adviserinfo-sec/search-firms`](../models/adviserinfo-sec/search-firms.md) | Find a firm's CRD before calling `get_firm`, or list advisers in a state or around a location. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adviserinfo-sec%2Fsearch-firms#inspect) |
| [`adviserinfo-sec/search-individuals`](../models/adviserinfo-sec/search-individuals.md) | Find a person's CRD before calling `get_individual`, or list the representatives registered at a firm. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adviserinfo-sec%2Fsearch-individuals#inspect) |
| [`adviserinfo-sec/suggest-locations`](../models/adviserinfo-sec/suggest-locations.md) | Resolve a partial city name to the exact `city`/`state` pair the search functions accept. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=adviserinfo-sec%2Fsuggest-locations#inspect) |

## Quick start

[Preview `adviserinfo-sec/get-firm` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=adviserinfo-sec%2Fget-firm) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adviserinfo-sec/get-firm", "crd": "7691"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
