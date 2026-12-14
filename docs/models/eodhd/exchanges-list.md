# EODHD Exchanges List API: pricing, parameters and code examples

`eodhd/exchanges-list` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country, and currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/exchanges-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/exchanges-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/exchanges-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/exchanges-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eodhd/exchanges-list` with the body above minus `model`.

## Details

One row per exchange, including the virtual CC, FOREX, MONEY, GBOND, and EUFUND codes, whose country fields read Unknown or are empty.

### When to use

List the exchanges EODHD covers, about 70, with the exchange code used as the ticker suffix, operating MICs, country, and currency. A successful call costs 10 Firecrawl credits. Use exchanges/symbols for the tickers on one exchange.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/exchanges-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "Code": "US",
    "Country": "USA",
    "CountryISO2": "US",
    "CountryISO3": "USA",
    "Currency": "USD",
    "Name": "USA Stocks",
    "OperatingMIC": "XNAS, XNYS, OTCM, XCBO"
  }
]
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/exchanges-list.json`](../../../catalog/models/eodhd/exchanges-list.json) · Store page: https://www.sandbase.ai/model/eodhd/exchanges-list
