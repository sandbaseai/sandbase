# Visor Vins Lookup API: pricing, parameters and code examples

`visor/vins-lookup` · data API · Visor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/visor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=visor%2Fvins-lookup#inspect)

**Price:** variable (reference: $0.2) · **Modes:** sync

Read a vehicle by VIN (base fields): status, build, and the latest known listing including title_status and vhr_url when present.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=visor%2Fvins-lookup#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=visor%2Fvins-lookup#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "visor/vins-lookup", "vin": "1HGCM82633A004352"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('visor/vins-lookup', {'vin': '1HGCM82633A004352'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("visor/vins-lookup", {
  "vin": "1HGCM82633A004352"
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
	result, err := c.Run(ctx, "visor/vins-lookup", sandbase.Params{
		"vin": "1HGCM82633A004352",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/visor/vins-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vin` | string | yes | 17-character VIN, case-insensitive. I, O, and Q are not valid VIN characters.  |

## Details

status is active, sold (can include cars on hold at retailers such as CarMax), or missing. latest_listing is null when Visor has no listing, and preserves vhr_url and title_status when present. Null fields are unknown.

### When to use

Read a vehicle by VIN (base fields): status, build, and the latest known listing including title_status and vhr_url when present. Visor covers only VINs seen in US dealer inventory (not general VIN decoding); an unseen VIN returns a free 404. 3 Firecrawl credits. Status sold can include cars on hold at retailers such as CarMax. Use vins/lookup-enriched for options or price_history expansions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/visor/vins-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vin": "<vin>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vin` | string | Yes | 17-character VIN, case-insensitive. I, O, and Q are not valid VIN characters. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "vin": "<vin>",
    "status": "<status>",
    "build": {},
    "latest_listing": {}
  }
}
```

### Notes

- Data comes from Visor and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/visor/vins-lookup.json`](../../../catalog/models/visor/vins-lookup.json) · Store page: https://www.sandbase.ai/model/visor/vins-lookup
