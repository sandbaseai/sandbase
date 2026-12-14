# EODHD Symbols Search API: pricing, parameters and code examples

`eodhd/symbols-search` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** sync

Resolve a company name, ticker, or ISIN to EODHD tickers, with exchange, type, country, currency, ISIN, primary-listing flag, and previous close.

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/symbols-search", "query_string": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/symbols-search', {'query_string': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/symbols-search", {
  "query_string": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/symbols-search", sandbase.Params{
	"query_string": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/symbols-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Asset type filter.  |
| `limit` | number |  | Matches to return, 1 to 50. Default 15.  |
| `exchange` | string |  | Exchange code filter, such as US, LSE, or FOREX.  |
| `query_string` | string | yes | Ticker, company name, or ISIN, such as AAPL, Apple Inc, or US0378331005.  |

## Details

Matches ranked by popularity. Code plus Exchange is the ticker other routes take. An empty list is still billed.

### When to use

Resolve a company name, ticker, or ISIN to EODHD tickers, with exchange, type, country, currency, ISIN, primary-listing flag, and previous close. Searches active tickers only. A successful call costs 10 Firecrawl credits even when nothing matches. Join Code and Exchange as CODE.EXCHANGE for fundamentals/company, prices/eod, and corporate-actions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/symbols-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query_string": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query_string` | string | Yes | Ticker, company name, or ISIN, such as AAPL, Apple Inc, or US0378331005. |
| `limit` | number | No | Matches to return, 1 to 50. Default 15. |
| `type` | string | No | Asset type filter. |
| `exchange` | string | No | Exchange code filter, such as US, LSE, or FOREX. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "Code": "<Code>",
    "Exchange": "<Exchange>",
    "Name": "<Name>",
    "Type": "<Type>",
    "Country": "<Country>",
    "Currency": "<Currency>",
    "ISIN": "<ISIN>",
    "isPrimary": false,
    "previousClose": 0,
    "previousCloseDate": "<previousCloseDate>"
  }
]
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/symbols-search.json`](../../../catalog/models/eodhd/symbols-search.json) · Store page: https://www.sandbase.ai/model/eodhd/symbols-search
