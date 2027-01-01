# AEMPS API: 3 endpoints with pricing and code examples

Call 3 AEMPS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`aemps-es/get-medicine`](../models/aemps-es/get-medicine.md) | Retrieving active ingredients, ATC classifications, presentations, administration routes, and official PDF/HTML documents for a specific… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aemps-es%2Fget-medicine#inspect) |
| [`aemps-es/search-medicines`](../models/aemps-es/search-medicines.md) | Searching Spanish authorized medicines, registration numbers (nregistro), marketing authorization holders, prescription status, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aemps-es%2Fsearch-medicines#inspect) |
| [`aemps-es/search-news`](../models/aemps-es/search-news.md) | Finding recent AEMPS safety alerts, pharmacovigilance bulletins, and regulatory announcements in Spain. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=aemps-es%2Fsearch-news#inspect) |

## Quick start

[Preview `aemps-es/get-medicine` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=aemps-es%2Fget-medicine) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "aemps-es/get-medicine", "nregistro": "51347"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
