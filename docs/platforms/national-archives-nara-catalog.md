# National Archives (NARA) Catalog API: 4 endpoints with pricing and code examples

Call 4 National Archives (NARA) Catalog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`archives/get-1950-census-page`](../models/archives/get-1950-census-page.md) | Listing everyone on a 1950 census schedule page (a household and its neighbours) after search_1950_census, or from a pasted… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archives%2Fget-1950-census-page#inspect) |
| [`archives/get-record`](../models/archives/get-record.md) | Fetching complete archival metadata and digitized image/file URLs for a specific NARA Catalog NAID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archives%2Fget-record#inspect) |
| [`archives/search-1950-census`](../models/archives/search-1950-census.md) | Finding a person or household in the 1950 US federal census for genealogy or family history research; the only free, full-name-indexed US… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archives%2Fsearch-1950-census#inspect) |
| [`archives/search-records`](../models/archives/search-records.md) | Searching US National Archives historical documents, federal records, photographs, treaties, and digitized archival holdings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archives%2Fsearch-records#inspect) |

## Quick start

[Preview `archives/get-1950-census-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=archives%2Fget-1950-census-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "archives/get-1950-census-page", "schedule_id": "6101719"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
