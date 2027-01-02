# OECD Dimension Codes API: pricing, parameters and code examples

`oecd/list-codes` · data API · OECD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/oecd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=oecd%2Flist-codes#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

To find the exact code for a key position: the HS product code of galvanised steel in a BIMTS dataflow, the country code of a partner, a measure id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=oecd%2Flist-codes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=oecd%2Flist-codes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oecd/list-codes", "agency_id": "OECD.ITF", "dataflow_id": "DSD_TRENDS@DF_TRENDS", "dimension": "REF_AREA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oecd/list-codes', {'agency_id': 'OECD.ITF', 'dataflow_id': 'DSD_TRENDS@DF_TRENDS', 'dimension': 'REF_AREA'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("oecd/list-codes", {
  "agency_id": "OECD.ITF",
  "dataflow_id": "DSD_TRENDS@DF_TRENDS",
  "dimension": "REF_AREA"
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
	result, err := c.Run(ctx, "oecd/list-codes", sandbase.Params{
		"agency_id": "OECD.ITF",
		"dataflow_id": "DSD_TRENDS@DF_TRENDS",
		"dimension": "REF_AREA",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/oecd/list-codes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `query` | string |  | Case-insensitive substring of the code or name, for example `7210` or `galvan`.  |
| `offset` | number |  | Offset.  |
| `version` | string |  | Dataflow version such as 1.0, or `latest` (default). Pattern: ^(latest\|[0-9]+(\.[0-9]+)*)$.  |
| `agency_id` | string | yes | SDMX agency of the dataflow, as returned by search_datasets (for example OECD.SDD.TPS). Pattern: ^[A-Za-z0-9_.\-]{1,128}$.  |
| `dimension` | string | yes | Dimension id from get_dataset (for example PRODUCT_HS, REF_AREA, MEASURE). Pattern: ^[A-Za-z0-9_.\-]{1,128}$.  |
| `dataflow_id` | string | yes | Dataflow id, as returned by search_datasets (for example DSD_BIMTS_6D@DF_BIMTS_HS2017_6D). Pattern: ^[A-Za-z0-9_.@\-]{1,128}$.  |
| `available_only` | boolean |  | Only codes that carry data (default). False lists the whole codelist.  |

## Details

Returns the allowed codes and descriptive names for a specific dimension within an OECD dataflow. It requires the agency identifier, dataflow identifier, and dimension name, and supports optional substring search and pagination. By default, results only include codes that currently contain data.

### Use cases

- Look up the exact Harmonized System (HS) product code for goods before querying international trade dataflows.
- Identify valid country and regional area codes for a target geographic dimension.
- Find specific measure and unit identifiers required to query observations.
- Inspect the full code list of an OECD dimension by disabling data availability filtering.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oecd/list-codes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"agency_id": "OECD.SDD.TPS", "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D", "dimension": "PRODUCT_HS"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency_id` | string | Yes | SDMX agency of the dataflow, as returned by search_datasets (for example OECD.SDD.TPS). Pattern: ^[A-Za-z0-9_.\-]{1,128}$. |
| `available_only` | boolean | No | Only codes that carry data (default). False lists the whole codelist. |
| `dataflow_id` | string | Yes | Dataflow id, as returned by search_datasets (for example DSD_BIMTS_6D@DF_BIMTS_HS2017_6D). Pattern: ^[A-Za-z0-9_.@\-]{1,128}$. |
| `dimension` | string | Yes | Dimension id from get_dataset (for example PRODUCT_HS, REF_AREA, MEASURE). Pattern: ^[A-Za-z0-9_.\-]{1,128}$. |
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |
| `query` | string | No | Case-insensitive substring of the code or name, for example `7210` or `galvan`. |
| `version` | string | No | Dataflow version such as 1.0, or `latest` (default). Pattern: ^(latest/[0-9]+(\.[0-9]+)*)$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agency_id": "OECD.SDD.TPS",
  "available_only": true,
  "codes": [
    {
      "code": "HS17_3507",
      "name": "Enzymes; prepared enzymes not elsewhere specified or included",
      "parent": null
    }
  ],
  "data_explorer_url": "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_BIMTS@DF_BIMTS_HS2017_4D&df[ag]=OECD.SDD.TPS&df[vs]=1.0",
  "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D",
  "dimension": {
    "availability_known": true,
    "codelist": {
      "agency_id": "OECD",
      "id": "CL_PRODUCT_HS2017",
      "version": "1.0"
    },
    "id": "PRODUCT_HS",
    "name": "Product HS",
    "position": 5
  },
  "name": "Balanced international merchandise trade statistics (BIMTS) - HS2017-4D",
  "next_offset": "200",
  "observed_at_ms": 1798475037052,
  "offset": 0,
  "query": null,
  "returned": 200,
  "source_url": "https://sdmx.oecd.org/sti-public/rest/dataflow/OECD.SDD.TPS/DSD_BIMTS@DF_BIMTS_HS2017_4D/1.0?references=all&detail=referencepartial",
  "space": "sti-public",
  "total": 1224,
  "version": "1.0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `codes[].code` | Unique alphanumeric code representing a dimension value. |
| `codes[].name` | Human-readable label or description corresponding to the code. |
| `codes[].parent` | Identifier of the parent code in hierarchical codelists, or null if top-level. |
| `dimension.id` | Identifier of the queried dimension, such as PRODUCT_HS or REF_AREA. |
| `dimension.codelist.id` | Identifier of the underlying SDMX codelist defining this dimension. |
| `total` | Total count of codes matching the query criteria across all pages. |
| `returned` | Count of code items returned in the current response page. |
| `next_offset` | Offset value to provide in the subsequent request to fetch the next page. |

### Notes

- Obtain valid values for agency_id and dataflow_id using [oecd/search-datasets](search-datasets.md), and discover dimension identifiers using [oecd/get-dataset](get-dataset.md).
- Pagination is controlled through the offset and limit parameters, with next_offset providing the starting index for the next batch.
- Set available_only to false to list every code in the definition, including codes without recorded observations.
- The query parameter performs a case-insensitive substring search across both the code value and its text name.
- Data comes from OECD data and publications and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oecd/list-codes.json`](../../../catalog/models/oecd/list-codes.json) · Store page: https://www.sandbase.ai/model/oecd/list-codes
