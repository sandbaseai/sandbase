# Los Angeles Open Data API: 3 endpoints with pricing and code examples

Call 3 Los Angeles Open Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-lacity/contractor-activity`](../models/data-lacity/contractor-activity.md) | Who builds the most in Los Angeles for a permit type, ZIP or period; contractor market share for new construction, additions or pools. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-lacity%2Fcontractor-activity#inspect) |
| [`data-lacity/get-certificate`](../models/data-lacity/get-certificate.md) | After search_certificates, to see every published column of one certificate, or when you have an LADBS permit number and want its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-lacity%2Fget-certificate#inspect) |
| [`data-lacity/search-certificates`](../models/data-lacity/search-certificates.md) | Certificate history at a Los Angeles address or parcel, a contractor's completed jobs, newly completed buildings (new construction, ADUs,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-lacity%2Fsearch-certificates#inspect) |

## Quick start

[Preview `data-lacity/contractor-activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-lacity%2Fcontractor-activity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-lacity/contractor-activity", "issued_since": "2025-01-01"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
