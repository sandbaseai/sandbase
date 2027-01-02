# OECD Dataset Structure API: pricing, parameters and code examples

`oecd/get-dataset` · data API · OECD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/oecd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=oecd%2Fget-dataset#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

After search_datasets, before get_observations: learn the dimension order (key_template) and the valid codes to build a key.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=oecd%2Fget-dataset#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=oecd%2Fget-dataset#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oecd/get-dataset", "agency_id": "OECD.ITF", "dataflow_id": "DSD_TRENDS@DF_TRENDS"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oecd/get-dataset', {'agency_id': 'OECD.ITF', 'dataflow_id': 'DSD_TRENDS@DF_TRENDS'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("oecd/get-dataset", {
  "agency_id": "OECD.ITF",
  "dataflow_id": "DSD_TRENDS@DF_TRENDS"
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
	result, err := c.Run(ctx, "oecd/get-dataset", sandbase.Params{
		"agency_id": "OECD.ITF",
		"dataflow_id": "DSD_TRENDS@DF_TRENDS",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/oecd/get-dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `version` | string |  | Dataflow version such as 1.0, or `latest` (default). Pattern: ^(latest\|[0-9]+(\.[0-9]+)*)$.  |
| `agency_id` | string | yes | SDMX agency of the dataflow, as returned by search_datasets (for example OECD.SDD.TPS). Pattern: ^[A-Za-z0-9_.\-]{1,128}$.  |
| `dataflow_id` | string | yes | Dataflow id, as returned by search_datasets (for example DSD_BIMTS_6D@DF_BIMTS_HS2017_6D). Pattern: ^[A-Za-z0-9_.@\-]{1,128}$.  |

## Details

This endpoint returns the structural metadata of a specific OECD dataflow, including its dimensions, attributes, time coverage, observation count, and key template. It requires an agency ID, a dataflow ID, and an optional version string.

### Use cases

- Determine the exact ordering of dimensions defined in the key template before requesting observations.
- Inspect available dimension codelists and preview valid codes for filtering data.
- Check dataset temporal bounds and total observation count to evaluate data availability.
- Resolve the `latest` tag to a specific dataflow version and locate its SDMX source space.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oecd/get-dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"agency_id": "OECD.SDD.TPS", "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency_id` | string | Yes | SDMX agency of the dataflow, as returned by search_datasets (for example OECD.SDD.TPS). Pattern: ^[A-Za-z0-9_.\-]{1,128}$. |
| `dataflow_id` | string | Yes | Dataflow id, as returned by search_datasets (for example DSD_BIMTS_6D@DF_BIMTS_HS2017_6D). Pattern: ^[A-Za-z0-9_.@\-]{1,128}$. |
| `version` | string | No | Dataflow version such as 1.0, or `latest` (default). Pattern: ^(latest/[0-9]+(\.[0-9]+)*)$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agency_id": "OECD.SDD.TPS",
  "attributes": [
    {
      "attached_to": "observation",
      "codelist": "CL_OBS_STATUS",
      "dimensions": [],
      "id": "OBS_STATUS",
      "mandatory": false,
      "name": "Observation status"
    }
  ],
  "data_explorer_url": "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_BIMTS@DF_BIMTS_HS2017_4D&df[ag]=OECD.SDD.TPS&df[vs]=1.0",
  "data_structure": {
    "agency_id": "OECD.SDD.TPS",
    "id": "DSD_BIMTS",
    "name": "Balanced international merchandise trade statistics",
    "version": "1.1"
  },
  "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D",
  "description": "The OECD Balanced International Merchandise Trade Statistics (BIMTS) dataset provides a complete, consistent, and balanced matrix of international merchandis...",
  "dimensions": [
    {
      "availability_known": true,
      "code_count": 205,
      "codelist": {
        "agency_id": "OECD",
        "id": "CL_AREA",
        "version": "1.9"
      },
      "codes": [
        {
          "code": "IDN",
          "name": "Indonesia",
          "parent": "WXOECD"
        }
      ],
      "codes_truncated": true,
      "id": "REF_AREA",
      "name": "Reference area",
      "position": 0
    }
  ],
  "is_final": true,
  "key_template": "REF_AREA.COUNTERPART_AREA.TRADE_FLOW.PRODUCT_TYPE.PRODUCT_CPA.PRODUCT_HS.FREQ.UNIT_MEASURE.ADJUSTMENT",
  "name": "Balanced international merchandise trade statistics (BIMTS) - HS2017-4D",
  "observation_count": 286523484,
  "observed_at_ms": 1798475037694,
  "primary_measure": "OBS_VALUE",
  "source_url": "https://sdmx.oecd.org/sti-public/rest/dataflow/OECD.SDD.TPS/DSD_BIMTS@DF_BIMTS_HS2017_4D/1.0?references=all&detail=referencepartial",
  "space": "sti-public",
  "time_dimension": "TIME_PERIOD",
  "time_period_end": "2025-12-31",
  "time_period_start": "1995-01-01",
  "version": "1.0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `key_template` | Period-delimited list of dimension IDs representing the required order for constructing an SDMX series key. |
| `version` | Exact version of the dataflow resolved from the request, such as '1.0'. |
| `observation_count` | Total count of data points contained in the dataflow. |
| `time_period_start` | Earliest available date in the dataset formatted as YYYY-MM-DD. |
| `time_period_end` | Latest available date in the dataset formatted as YYYY-MM-DD. |
| `dimensions[].id` | Identifier for the dimension, matching its token in the key template. |
| `dimensions[].position` | Zero-indexed integer indicating the position of the dimension in the key structure. |
| `dimensions[].codes[].code` | Alphanumeric code value used to filter on this dimension. |
| `dimensions[].codes_truncated` | Boolean flag indicating whether the returned list of codes is only a preview rather than the full codelist. |
| `attributes[].id` | Identifier for dataset-level or observation-level metadata attributes, such as status or unit multipliers. |

### Notes

- Use identifiers found via [oecd/search-datasets](search-datasets.md) for the `agency_id` and `dataflow_id` parameters.
- The `version` parameter defaults to `latest` but accepts explicit version numbers matching semver-like formats.
- When `codes_truncated` is true, query [oecd/list-codes](list-codes.md) to fetch the complete set of valid codes for that dimension.
- Construct the query key using `key_template` before requesting data via [oecd/get-observations](get-observations.md).
- Data comes from OECD data and publications and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oecd/get-dataset.json`](../../../catalog/models/oecd/get-dataset.json) · Store page: https://www.sandbase.ai/model/oecd/get-dataset
