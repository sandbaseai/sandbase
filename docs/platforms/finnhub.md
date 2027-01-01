# Finnhub API: 2 endpoints with pricing and code examples

Call 2 Finnhub endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`finnhub-gateway/companies-profile`](../models/finnhub-gateway/companies-profile.md) | Read one listed company's name, exchange, country, currency, IPO date, market capitalization, shares outstanding, website, logo, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finnhub-gateway%2Fcompanies-profile#inspect) |
| [`finnhub-gateway/symbols-search`](../models/finnhub-gateway/symbols-search.md) | Resolve a company name, ticker fragment, ISIN, or CUSIP to Finnhub symbols with their description and security type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=finnhub-gateway%2Fsymbols-search#inspect) |

## Quick start

[Preview `finnhub-gateway/companies-profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=finnhub-gateway%2Fcompanies-profile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "finnhub-gateway/companies-profile", "symbol": "<symbol>"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
