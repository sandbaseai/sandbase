# CFPB API: 3 endpoints with pricing and code examples

Call 3 CFPB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`consumerfinance/get-complaint`](../models/consumerfinance/get-complaint.md) | Fetching full details for a specific CFPB consumer complaint ID. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=consumerfinance%2Fget-complaint#inspect) |
| [`consumerfinance/list-newsroom`](../models/consumerfinance/list-newsroom.md) | Tracking latest CFPB rulemaking announcements, enforcement press releases, and policy updates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=consumerfinance%2Flist-newsroom#inspect) |
| [`consumerfinance/search-complaints`](../models/consumerfinance/search-complaints.md) | Searching US consumer financial complaints filed with the CFPB against banks, lenders, mortgage servicers, or credit bureaus. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=consumerfinance%2Fsearch-complaints#inspect) |

## Quick start

[Preview `consumerfinance/get-complaint` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=consumerfinance%2Fget-complaint) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "consumerfinance/get-complaint", "complaint_id": "36648962"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
