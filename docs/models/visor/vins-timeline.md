# Visor Vins Timeline API: pricing, parameters and code examples

`visor/vins-timeline` · data API · Visor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/visor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=visor%2Fvins-timeline#inspect)

**Price:** variable (reference: $0.2) · **Modes:** sync

Read the dated observations Visor holds for one VIN (beta, partial coverage, not a vehicle history report): build month, dealer stays, auctions, archive listings, and open public records such as crashes, inspections,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=visor%2Fvins-timeline#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=visor%2Fvins-timeline#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "visor/vins-timeline", "vin": "1HGCM82633A004352"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('visor/vins-timeline', {'vin': '1HGCM82633A004352'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("visor/vins-timeline", {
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
	result, err := c.Run(ctx, "visor/vins-timeline", sandbase.Params{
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

Same call via the path form: `POST /v1/api/visor/vins-timeline` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vin` | string | yes | 17-character VIN, case-insensitive. I, O, and Q are not valid VIN characters.  |
| `kind` | string |  | Comma-separated observation kinds: dealer_listing, auction, archive_listing, inspection, registration, commercial_use, crash, impound, build_month. Omit for all kinds. A filtered request on a known VIN is billed even…  |
| `sort` | string |  | desc (newest first, default) or asc (oldest first).  |
| `limit` | number |  | Maximum observations to return. Defaults to 100; maximum 200.  |
| `offset` | number |  | Zero-based offset into the filtered timeline. Defaults to 0.  |
| `source_class` | string |  | Comma-separated source classes: visor_tracked, historical_archive, public_record. Omit for all.  |

## Details

observations are ordered by sort. summary rolls up the matching observations. meta.coverage lists the datasets covered and meta.has_more says whether another page exists.

### When to use

Read the dated observations Visor holds for one VIN (beta, partial coverage, not a vehicle history report): build month, dealer stays, auctions, archive listings, and open public records such as crashes, inspections, registrations, commercial use, and impounds. 8 Firecrawl credits. A VIN Visor has never seen is a free 404; a filtered call on a known VIN is charged even with no observations. Absence of an observation does not mean a clean history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/visor/vins-timeline" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vin": "<vin>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `vin` | string | Yes | 17-character VIN, case-insensitive. I, O, and Q are not valid VIN characters. |
| `kind` | string | No | Comma-separated observation kinds: dealer_listing, auction, archive_listing, inspection, registration, commercial_use, crash, impound, build_month. Omit for all kinds. A filtered request on a known VIN is billed even when it returns no observations. |
| `source_class` | string | No | Comma-separated source classes: visor_tracked, historical_archive, public_record. Omit for all. |
| `sort` | string | No | desc (newest first, default) or asc (oldest first). |
| `limit` | number | No | Maximum observations to return. Defaults to 100; maximum 200. |
| `offset` | number | No | Zero-based offset into the filtered timeline. Defaults to 0. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "vin": "<vin>",
      "summary": {},
      "observations": []
    }
  ]
}
```

### Notes

- Data comes from Visor and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/visor/vins-timeline.json`](../../../catalog/models/visor/vins-timeline.json) · Store page: https://www.sandbase.ai/model/visor/vins-timeline
