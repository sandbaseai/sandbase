# MyFloridaLicense API: 4 endpoints with pricing and code examples

Call 4 MyFloridaLicense endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`myfloridalicense/get-license-complaints`](../models/myfloridalicense/get-license-complaints.md) | With a detail_id from search_licenses, to check for published complaints or discipline before the licensee detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=myfloridalicense%2Fget-license-complaints#inspect) |
| [`myfloridalicense/get-license-detail`](../models/myfloridalicense/get-license-detail.md) | After search_licenses, with a row's detail_id, for the full license record and current status. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=myfloridalicense%2Fget-license-detail#inspect) |
| [`myfloridalicense/get-license-relations`](../models/myfloridalicense/get-license-relations.md) | With a detail_id from search_licenses, to see which business a contractor qualifies or who qualifies a business. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=myfloridalicense%2Fget-license-relations#inspect) |
| [`myfloridalicense/search-licenses`](../models/myfloridalicense/search-licenses.md) | Start here to find a licensee and its detail_id; then call get_license_detail for the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=myfloridalicense%2Fsearch-licenses#inspect) |

## Quick start

[Preview `myfloridalicense/get-license-complaints` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=myfloridalicense%2Fget-license-complaints) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "myfloridalicense/get-license-complaints", "detail_id": "E941FBE6942475F84E3177712B2CF505"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
