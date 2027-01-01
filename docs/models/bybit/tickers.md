# Bybit Tickers API: pricing, parameters and code examples

`bybit/tickers` · data API · Bybit · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bybit.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bybit%2Ftickers#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Last price and 24h change for spot, derivatives (future) and option symbols in one call, from the web app's aggregated tickers endpoint.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bybit%2Ftickers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bybit%2Ftickers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bybit/tickers", "items": [{"symbol": "KORUUSDT", "category": "future"}, {"symbol": "BTCUSDT", "category": "spot"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bybit/tickers', {'items': [{'symbol': 'KORUUSDT', 'category': 'future'}, {'symbol': 'BTCUSDT', 'category': 'spot'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bybit/tickers", {
  "items": [
    {
      "symbol": "KORUUSDT",
      "category": "future"
    },
    {
      "symbol": "BTCUSDT",
      "category": "spot"
    }
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "bybit/tickers", sandbase.Params{
		"items": []any{map[string]any{
			"symbol": "KORUUSDT",
			"category": "future",
		}, map[string]any{
			"symbol": "BTCUSDT",
			"category": "spot",
		}},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bybit/tickers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `items` | array | yes | Items.  |

## Details

Last price and 24h change for spot, derivatives (future) and option symbols in one call, from the web app's aggregated tickers endpoint.

### When to use

Mixed spot and derivatives price reads (e.g. BTCUSDT spot and KORUUSDT future together). For mark/index price use `prices`. Items Bybit does not know come back in `missing`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bybit/tickers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `items` | array<string> | Yes | Items. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "missing": [],
  "observed_at_ms": 1793975037037,
  "source_url": "https://www.bybit.com/x-api/siteapi/unified/quote/agg/tickers",
  "tickers": [
    {
      "category": "spot",
      "change_24h": "-0.0472",
      "price": "75663.1",
      "symbol": "BTCUSDT"
    }
  ],
  "time_now_ms": 1793975036852
}
```

### Notes

- Data comes from Bybit and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bybit/tickers.json`](../../../catalog/models/bybit/tickers.json) · Store page: https://www.sandbase.ai/model/bybit/tickers
