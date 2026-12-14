# Hyperliquid Exchange Stats API: pricing, parameters and code examples

`hyperliquid/exchange-stats` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

A quick health and size read of the exchange; the at-cap list tells which markets cannot take new open interest right now.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/exchange-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/exchange-stats', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/exchange-stats", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/exchange-stats", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/hyperliquid/exchange-stats` with the body above minus `model`.

## Details

Exchange-wide totals (all-time and 24h volume, user count, open interest) and the perps currently at their open-interest cap.

### When to use

A quick health and size read of the exchange; the at-cap list tells which markets cannot take new open interest right now.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/exchange-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "at_open_interest_cap": [
    "CANTO"
  ],
  "daily_volume": 9840173626.534851,
  "observed_at_ms": 1790118578959,
  "open_interest": "18057612537.8566093445",
  "total_volume": 5653190838511.517,
  "user_count": 2610570
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/exchange-stats.json`](../../../catalog/models/hyperliquid/exchange-stats.json) · Store page: https://www.sandbase.ai/model/hyperliquid/exchange-stats
