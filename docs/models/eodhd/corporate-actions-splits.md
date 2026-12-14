# EODHD Corporate Actions Splits API: pricing, parameters and code examples

`eodhd/corporate-actions-splits` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List stock splits, reverse splits, and share reorganisations for one instrument with the exact ratio.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/corporate-actions-splits", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/corporate-actions-splits', {'ticker': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/corporate-actions-splits", {
  "ticker": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/corporate-actions-splits", sandbase.Params{
	"ticker": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/corporate-actions-splits` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Window end, YYYY-MM-DD, inclusive.  |
| `from` | string |  | Split-date window start, YYYY-MM-DD, inclusive. Omit for the full history.  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

One row per split. split is new shares over old shares as two fixed-point numbers, such as 4.000000/1.000000; a smaller first number is a reverse split. An empty list is still billed. A 404 costs nothing.

### When to use

List stock splits, reverse splits, and share reorganisations for one instrument with the exact ratio. A successful call costs 10 Firecrawl credits, including an empty list. Use corporate-actions/dividends for payouts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/corporate-actions-splits" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `from` | string | No | Split-date window start, YYYY-MM-DD, inclusive. Omit for the full history. |
| `to` | string | No | Window end, YYYY-MM-DD, inclusive. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "date": "1987-06-16",
    "split": "2.000000/1.000000"
  }
]
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/corporate-actions-splits.json`](../../../catalog/models/eodhd/corporate-actions-splits.json) · Store page: https://www.sandbase.ai/model/eodhd/corporate-actions-splits
