# NHTSA Vehicle Complaints API: pricing, parameters and code examples

`nhtsa/vehicle-complaints` · data API · NHTSA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nhtsa.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nhtsa%2Fvehicle-complaints#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Review owner-reported problems for a year/make/model; pass next_offset to continue.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nhtsa%2Fvehicle-complaints#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nhtsa%2Fvehicle-complaints#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nhtsa/vehicle-complaints", "make": "TOYOTA", "model_param": "CAMRY", "model_year": 2020}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nhtsa/vehicle-complaints', {'make': 'TOYOTA', 'model_param': 'CAMRY', 'model_year': 2020})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nhtsa/vehicle-complaints", {
  "make": "TOYOTA",
  "model_param": "CAMRY",
  "model_year": 2020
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
	result, err := c.Run(ctx, "nhtsa/vehicle-complaints", sandbase.Params{
		"make": "TOYOTA",
		"model_param": "CAMRY",
		"model_year": 2020,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nhtsa/vehicle-complaints` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `max` | number |  | Page size.  |
| `make` | string | yes | Make as NHTSA lists it (case-insensitive), e.g. 'toyota'.  |
| `offset` | number |  | Offset.  |
| `model_year` | number | yes | Model year.  |
| `model_param` | string | yes | Model as NHTSA lists it for that year and make (case-insensitive; spaces and punctuation may differ, e.g. 'cr-v' or 'crv'), e.g. 'camry'. vehicle_options with model_year and make lists the names. A name NHTSA does not…  |

## Details

Consumer complaints filed with NHTSA for a model year, make and model, from the documented public complaints API. NHTSA returns the whole set in one response; this function pages it client-side by offset. NHTSA files complaints under the names of its model list, some of them trim-level (2017 Volvo: 'XC90 T5', 'XC90 T6', 'XC90 T8'); a model NHTSA does not list for that year and make, or a partial name such as 'xc90' that matches several listed names, is rejected with the listed names. A listed model with no complaints is an empty list.

### When to use

Review owner-reported problems for a year/make/model; pass next_offset to continue.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nhtsa/vehicle-complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"make": "TOYOTA", "model_param": "CAMRY", "model_year": 1949}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `make` | string | Yes | Make as NHTSA lists it (case-insensitive), e.g. 'toyota'. |
| `max` | number | No | Page size. |
| `model_param` | string | Yes | Model as NHTSA lists it for that year and make (case-insensitive; spaces and punctuation may differ, e.g. 'cr-v' or 'crv'), e.g. 'camry'. vehicle_options with model_year and make lists the names. A name NHTSA does not list, or one that matches several listed names (e.g. 'silverado' for 'SILVERADO 1500' and 'SILVERADO 2500'), is rejected with the listed names. |
| `model_year` | number | Yes | Model year. |
| `offset` | number | No | Offset. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complaints": [
    {
      "components": [
        "ELECTRICAL SYSTEM"
      ],
      "crash": false,
      "date_filed": "2026-09-17",
      "date_of_incident": "2021-06-01",
      "deaths": 0,
      "fire": false,
      "injuries": 0,
      "manufacturer": "Toyota Motor Corporation",
      "odi_number": 11765004,
      "products": [
        {
          "make": "TOYOTA",
          "manufacturer": "Toyota Motor Corporation",
          "model": "CAMRY",
          "model_year": "2020",
          "type": "Vehicle"
        }
      ],
      "source_url": "https://api.nhtsa.gov/complaints/odinumber?odinumber=11765004",
      "summary": "My car sputters and dies while driving. It looses power when I push the gas to take my turn at a light or intersection. The emergency brake has come on multi...",
      "vin_prefix": "4T1K61AK7LU"
    }
  ],
  "count": 3,
  "next_offset": 3,
  "observed_at_ms": 1790225015371,
  "offset": 0,
  "total": 273,
  "vehicle": {
    "make": "TOYOTA",
    "model": "CAMRY",
    "model_year": 2020
  }
}
```

### Notes

- Data comes from NHTSA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nhtsa/vehicle-complaints.json`](../../../catalog/models/nhtsa/vehicle-complaints.json) · Store page: https://www.sandbase.ai/model/nhtsa/vehicle-complaints
