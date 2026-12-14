# EODHD Exchanges Symbols API: pricing, parameters and code examples

`eodhd/exchanges-symbols` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List every active or delisted ticker on one exchange, or check whether specific codes are covered there with symbols.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/exchanges-symbols", "exchangeCode": "US"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/exchanges-symbols', {'exchangeCode': 'US'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/exchanges-symbols", {
  "exchangeCode": "US"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/exchanges-symbols", sandbase.Params{
	"exchangeCode": "US",
})
```

Same call via the path form: `POST /v1/api/eodhd/exchanges-symbols` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Instrument type filter.  |
| `symbols` | string |  | Up to 10 codes without the exchange suffix, comma-separated, such as CDR,PKN. Unknown codes are skipped.  |
| `delisted` | number |  | 1 returns delisted tickers instead of active ones. Default 0.  |
| `exchangeCode` | string | yes | One exchange code from exchanges/list, such as US, LSE, XETRA, or CC. Venue codes such as NYSE and NASDAQ also work.  |

## Details

One row per ticker. Code has no exchange suffix. On the composite US code, Exchange is the venue. Isin is often null. An empty list is still billed. A 404 means an unknown exchange and costs nothing.

### When to use

List every active or delisted ticker on one exchange, or check whether specific codes are covered there with symbols. The full list is not paginated: US is about 51,600 rows and 7.7 MB, so narrow with type or symbols when you can. A successful call costs 10 Firecrawl credits. Use symbols/search to find one instrument by name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/exchanges-symbols" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"exchangeCode": "US"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `exchangeCode` | string | Yes | One exchange code from exchanges/list, such as US, LSE, XETRA, or CC. Venue codes such as NYSE and NASDAQ also work. |
| `delisted` | number | No | 1 returns delisted tickers instead of active ones. Default 0. |
| `type` | string | No | Instrument type filter. |
| `symbols` | string | No | Up to 10 codes without the exchange suffix, comma-separated, such as CDR,PKN. Unknown codes are skipped. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "Code": "^MGTN",
    "Country": "USA",
    "Currency": "USD",
    "Exchange": "US",
    "Isin": null,
    "Name": "CBOE MAGNIFICENT 10 INDEX",
    "Type": "INDEX"
  }
]
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/exchanges-symbols.json`](../../../catalog/models/eodhd/exchanges-symbols.json) · Store page: https://www.sandbase.ai/model/eodhd/exchanges-symbols
