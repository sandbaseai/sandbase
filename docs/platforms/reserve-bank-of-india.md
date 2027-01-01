# Reserve Bank of India API: 3 endpoints with pricing and code examples

Call 3 Reserve Bank of India endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rbi-org-in/get-current-rates`](../models/rbi-org-in/get-current-rates.md) | Checking current RBI monetary policy rates, CRR/SLR ratios, or official INR reference exchange rates. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=rbi-org-in%2Fget-current-rates#inspect) |
| [`rbi-org-in/get-document`](../models/rbi-org-in/get-document.md) | Reading the full text of a specific RBI circular, notification, or press release returned by list_feed. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=rbi-org-in%2Fget-document#inspect) |
| [`rbi-org-in/list-feed`](../models/rbi-org-in/list-feed.md) | Listing latest RBI notifications, master directions, press releases, speeches, or tenders with optional keyword filtering. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=rbi-org-in%2Flist-feed#inspect) |

## Quick start

[Preview `rbi-org-in/get-current-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rbi-org-in%2Fget-current-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rbi-org-in/get-current-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
