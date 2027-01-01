# Open Topo Data Elevation API Get Elevations Batch API: pricing, parameters and code examples

`api-opentopodata/get-elevations-batch` · data API · Open Topo Data Elevation API · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/open-topo-data-elevation-api.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=api-opentopodata%2Fget-elevations-batch#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Query elevations for multiple points or an elevation profile in one API call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=api-opentopodata%2Fget-elevations-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=api-opentopodata%2Fget-elevations-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "api-opentopodata/get-elevations-batch", "locations": [{"lat": 37.7749, "lon": -122.4194}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('api-opentopodata/get-elevations-batch', {'locations': [{'lat': 37.7749, 'lon': -122.4194}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("api-opentopodata/get-elevations-batch", {
  "locations": [
    {
      "lat": 37.7749,
      "lon": -122.4194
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
	result, err := c.Run(ctx, "api-opentopodata/get-elevations-batch", sandbase.Params{
		"locations": []any{map[string]any{
			"lat": 37.7749,
			"lon": -122.4194,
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

Same call via the path form: `POST /v1/api/api-opentopodata/get-elevations-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dataset` | string |  | DEM dataset slug such as etopo1 (default) or srtm90m.  |
| `locations` | array | yes | List of 1 to 100 latitude/longitude coordinate objects.  |
| `interpolation` | string |  | Interpolation method (default bilinear).  |

## Details

Look up terrain elevations in meters for up to 100 coordinates in a single request.

### When to use

Query elevations for multiple points or an elevation profile in one API call.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/api-opentopodata/get-elevations-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"locations": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dataset` | string | No | DEM dataset slug such as etopo1 (default) or srtm90m. |
| `interpolation` | string | No | Interpolation method (default bilinear). |
| `locations` | array<string> | Yes | List of 1 to 100 latitude/longitude coordinate objects. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "etopo1",
  "results": [
    {
      "dataset": "etopo1",
      "elevation_meters": 31,
      "latitude": 37.7749,
      "longitude": -122.4194
    }
  ],
  "source_url": "https://api.opentopodata.org/v1/etopo1?locations=37.7749%2C-122.4194%7C27.9881%2C86.925",
  "total": 2
}
```

### Notes

- Data comes from Open Topo Data Elevation API and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/api-opentopodata/get-elevations-batch.json`](../../../catalog/models/api-opentopodata/get-elevations-batch.json) · Store page: https://www.sandbase.ai/model/api-opentopodata/get-elevations-batch
