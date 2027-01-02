# Visor Specs Configuration API: pricing, parameters and code examples

`visor/specs-configuration` · data API · Visor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/visor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=visor%2Fspecs-configuration#inspect)

**Price:** variable (reference: $0.001) · **Modes:** sync

Read one configuration's attributes, options, and colors.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=visor%2Fspecs-configuration#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=visor%2Fspecs-configuration#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "visor/specs-configuration", "make": "ford", "model_param": "f_150", "year": "2023", "trim": "lariat", "configuration": "supercrew_4x4_55_35_ecoboost"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('visor/specs-configuration', {'make': 'ford', 'model_param': 'f_150', 'year': '2023', 'trim': 'lariat', 'configuration': 'supercrew_4x4_55_35_ecoboost'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("visor/specs-configuration", {
  "make": "ford",
  "model_param": "f_150",
  "year": "2023",
  "trim": "lariat",
  "configuration": "supercrew_4x4_55_35_ecoboost"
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
	result, err := c.Run(ctx, "visor/specs-configuration", sandbase.Params{
		"make": "ford",
		"model_param": "f_150",
		"year": "2023",
		"trim": "lariat",
		"configuration": "supercrew_4x4_55_35_ecoboost",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/visor/specs-configuration` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make` | string | yes | Make slug, such as ford.  |
| `trim` | string | yes | Trim slug, such as lariat.  |
| `year` | string | yes | Four-digit model year.  |
| `model_param` | string | yes | Model slug, such as f_150.  |
| `configuration` | string | yes | Configuration slug, such as 4x4_supercrew_35l_ecoboost.  |

## Details

One OpenSpec node. null means unknown, not unequipped or zero. children and parent are absent or null at the ends of the tree.

### When to use

Read one configuration's attributes, options, and colors. Free. Use the configuration slug from the spec_ref. An unknown ref is a free 404.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/visor/specs-configuration" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"make": "<make>", "model_param": "<model>", "year": "0", "trim": "<trim>", "configuration": "4x4_supercrew_35l_ecoboost"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `make` | string | Yes | Make slug, such as ford. |
| `model_param` | string | Yes | Model slug, such as f_150. |
| `year` | string | Yes | Four-digit model year. |
| `trim` | string | Yes | Trim slug, such as lariat. |
| `configuration` | string | Yes | Configuration slug, such as 4x4_supercrew_35l_ecoboost. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "spec_ref": "<spec_ref>",
    "level": "<level>",
    "name": "<name>",
    "parent": {},
    "children": []
  }
}
```

### Notes

- Data comes from Visor and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/visor/specs-configuration.json`](../../../catalog/models/visor/specs-configuration.json) · Store page: https://www.sandbase.ai/model/visor/specs-configuration
