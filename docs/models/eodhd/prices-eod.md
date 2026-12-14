# EODHD Prices Eod API: pricing, parameters and code examples

`eodhd/prices-eod` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** sync

Read daily, weekly, or monthly OHLCV history with a split- and dividend-adjusted close for one stock, ETF, fund, index, forex pair, or cryptocurrency on 70+ exchanges.

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/prices-eod", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/prices-eod', {'ticker': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/prices-eod", {
  "ticker": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/prices-eod", sandbase.Params{
	"ticker": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/prices-eod` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Window end, YYYY-MM-DD, inclusive.  |
| `from` | string |  | Window start, YYYY-MM-DD, inclusive. Without from and to EODHD returns the whole history, which can be over 20,000 rows.  |
| `order` | string |  | a oldest first, d newest first. Default a.  |
| `period` | string |  | Bar size: d daily, w weekly, m monthly. Default d.  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

One row per bar. open, high, low, and close are as traded. adjusted_close is adjusted for splits and dividends; volume is split-adjusted. Weekly and monthly bars are dated on the first trading day of the period. The rows carry no link. The result's sourceAttribution.url (also in attribution) is the ticker's public summary page on eodhd.com, to cite beside the prices; it is present only when that page was confirmed to exist, and absent for delisted tickers, exchanges without summary pages (LSE, TSE, HK, MI, NSE, JSE, INDX among them), tickers without an exchange suffix, and empty answers. An empty list is still billed. A 404 costs nothing.

### When to use

Read daily, weekly, or monthly OHLCV history with a split- and dividend-adjusted close for one stock, ETF, fund, index, forex pair, or cryptocurrency on 70+ exchanges. Set from and to to bound the series. A successful call costs 10 Firecrawl credits, including an empty window. Use corporate-actions/dividends or corporate-actions/splits for the events behind the adjustment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/prices-eod" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `from` | string | No | Window start, YYYY-MM-DD, inclusive. Without from and to EODHD returns the whole history, which can be over 20,000 rows. |
| `to` | string | No | Window end, YYYY-MM-DD, inclusive. |
| `period` | string | No | Bar size: d daily, w weekly, m monthly. Default d. |
| `order` | string | No | a oldest first, d newest first. Default a. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "date": "<date>",
    "open": 0,
    "high": 0,
    "low": 0,
    "close": 0,
    "adjusted_close": 0,
    "volume": 0
  }
]
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/prices-eod.json`](../../../catalog/models/eodhd/prices-eod.json) · Store page: https://www.sandbase.ai/model/eodhd/prices-eod
