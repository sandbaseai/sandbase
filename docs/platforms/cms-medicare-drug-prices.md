# CMS Medicare Drug Prices API: 3 endpoints with pricing and code examples

Call 3 CMS Medicare Drug Prices endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cms/asp-pricing-payment-limit-history`](../models/cms/asp-pricing-payment-limit-history.md) | For "how has Medicare's Part B payment limit for Keytruda (J9271) changed since 2021", "track a biosimilar's payment limit quarter by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cms%2Fasp-pricing-payment-limit-history#inspect) |
| [`cms/asp-pricing-payment-limits`](../models/cms/asp-pricing-payment-limits.md) | For "what does Medicare Part B salary for Keytruda this quarter", "what is the ASP payment limit for J9271", "which HCPCS code bills NDC… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cms%2Fasp-pricing-payment-limits#inspect) |
| [`cms/negotiated-prices-search`](../models/cms/negotiated-prices-search.md) | For "what is Medicare's negotiated price for Eliquis in 2026 and 2027", "which drugs were selected for 2028", "does NDC 00169-4130-13 have… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cms%2Fnegotiated-prices-search#inspect) |

## Quick start

[Preview `cms/asp-pricing-payment-limit-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cms%2Fasp-pricing-payment-limit-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cms/asp-pricing-payment-limit-history", "hcpcs": "J9271"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
