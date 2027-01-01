# Bloomberg OpenFIGI API: 3 endpoints with pricing and code examples

Call 3 Bloomberg OpenFIGI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openfigi/list-mapping-values`](../models/openfigi/list-mapping-values.md) | When you need valid values for OpenFIGI mapping or search filters. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openfigi%2Flist-mapping-values#inspect) |
| [`openfigi/map-identifier`](../models/openfigi/map-identifier.md) | When you have a ticker, ISIN, CUSIP, SEDOL, or FIGI and want canonical OpenFIGI identifiers, security type, market sector, and exchange… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openfigi%2Fmap-identifier#inspect) |
| [`openfigi/search-instruments`](../models/openfigi/search-instruments.md) | When you have a company name or keyword and want matching FIGIs, tickers, and exchange listings. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openfigi%2Fsearch-instruments#inspect) |

## Quick start

[Preview `openfigi/list-mapping-values` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openfigi%2Flist-mapping-values) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openfigi/list-mapping-values", "key": "idType"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
