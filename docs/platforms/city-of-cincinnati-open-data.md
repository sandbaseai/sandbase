# City of Cincinnati Open Data API: 4 endpoints with pricing and code examples

Call 4 City of Cincinnati Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-cincinnati-oh/contractor-activity`](../models/data-cincinnati-oh/contractor-activity.md) | Who is most active in Cincinnati for a permit type, ZIP or period; contractor market share; finding a contractor's exact published name… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cincinnati-oh%2Fcontractor-activity#inspect) |
| [`data-cincinnati-oh/get-permit`](../models/data-cincinnati-oh/get-permit.md) | A permit number from search_permits, a CAGIS ezTrak link or a document, when every work item, status and contractor is needed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cincinnati-oh%2Fget-permit#inspect) |
| [`data-cincinnati-oh/search-code-cases`](../models/data-cincinnati-oh/search-code-cases.md) | Violations, vacant building orders or open complaints at a Cincinnati address before or after a permit search; new or changed cases since… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cincinnati-oh%2Fsearch-code-cases#inspect) |
| [`data-cincinnati-oh/search-permits`](../models/data-cincinnati-oh/search-permits.md) | Permit history at a Cincinnati address or parcel, a contractor's jobs, new applications or issued permits since a date, large projects… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-cincinnati-oh%2Fsearch-permits#inspect) |

## Quick start

[Preview `data-cincinnati-oh/contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-cincinnati-oh%2Fcontractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-cincinnati-oh/contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
