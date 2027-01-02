# OECD Data Explorer SDMX API Source Status API: pricing, parameters and code examples

`sdmx-oecd/source-status` · data API · OECD Data Explorer SDMX API · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/oecd-data-explorer-sdmx-api.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sdmx-oecd%2Fsource-status#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Before or between records_list pulls: compare `version` and `obs_count` (or `content_hash`) with the last pull to know whether the segment changed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sdmx-oecd%2Fsource-status#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sdmx-oecd%2Fsource-status#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sdmx-oecd/source-status", "dataflow": "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sdmx-oecd/source-status', {'dataflow': 'OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sdmx-oecd/source-status", {
  "dataflow": "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD"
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
	result, err := c.Run(ctx, "sdmx-oecd/source-status", sandbase.Params{
		"dataflow": "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sdmx-oecd/source-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `key` | string |  | Raw SDMX series key in dimension order (see structure_get); empty position = wildcard, `+` joins codes. Prefer `filters`, which cannot get the positions wrong. Pattern: ^(all\|[A-Za-z0-9_@+.-]*)$.  |
| `filters` | object |  | Codes per dimension id, e.g. {"REF_AREA": "USA", "FREQ": "Q", "TRADE_FLOW": ["X", "M"]}. Countries go in REF_AREA as ISO3 codes; dimensions left out are wildcards. structure_get lists the dimension ids and the codes…  |
| `dataflow` | string | yes | AGENCY:ID(VERSION) or AGENCY:ID (latest), e.g. OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD.  |
| `end_period` | string |  | Pattern: ^[0-9]{4}(-(0[1-9]\|1[0-2]\|Q[1-4]\|S[12]\|W[0-5][0-9])(-(0[1-9]\|[12][0-9]\|3[01]))?)?$.  |
| `include_hash` | boolean |  | Download the CSV segment and return its canonical SHA-256 and size. Costs one data download; the segment must be under 50,000 observations.  |
| `start_period` | string |  | SDMX period: 2020, 2026-01, 2024-Q1. Pattern: ^[0-9]{4}(-(0[1-9]\|1[0-2]\|Q[1-4]\|S[12]\|W[0-5][0-9])(-(0[1-9]\|[12][0-9]\|3[01]))?)?$.  |

## Details

This endpoint returns status and constraint metadata for a filtered segment of an OECD dataflow, including the observation count, time range, and present dimension codes. It requires a target `dataflow` identifier along with dimension selection criteria passed either as a `filters` object or a raw SDMX `key`. It can optionally compute a canonical SHA-256 hash of the matching CSV segment.

### Use cases

- Check whether a dataset has updated by comparing `obs_count`, `version`, or `content_hash` against a previous pull.
- Verify which dimension codes and date ranges contain observations for a country before extracting records.
- Retrieve the direct SDMX-CSV file URL for a specific dataflow selection.
- Assess observation volume before initiating large batch ingestions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sdmx-oecd/source-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataflow": "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD(2.0)", "filters": {"REF_AREA": "USA"}}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dataflow` | string | Yes | AGENCY:ID(VERSION) or AGENCY:ID (latest), e.g. OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD. |
| `end_period` | string | No | Pattern: ^[0-9]{4}(-(0[1-9]/1[0-2]/Q[1-4]/S[12]/W[0-5][0-9])(-(0[1-9]/[12][0-9]/3[01]))?)?$. |
| `filters` | object | No | Codes per dimension id, e.g. {"REF_AREA": "USA", "FREQ": "Q", "TRADE_FLOW": ["X", "M"]}. Countries go in REF_AREA as ISO3 codes; dimensions left out are wildcards. structure_get lists the dimension ids and the codes with data. Use instead of `key`. |
| `include_hash` | boolean | No | Download the CSV segment and return its canonical SHA-256 and size. Costs one data download; the segment must be under 50,000 observations. |
| `key` | string | No | Raw SDMX series key in dimension order (see structure_get); empty position = wildcard, `+` joins codes. Prefer `filters`, which cannot get the positions wrong. Pattern: ^(all/[A-Za-z0-9_@+.-]*)$. |
| `start_period` | string | No | SDMX period: 2020, 2026-01, 2024-Q1. Pattern: ^[0-9]{4}(-(0[1-9]/1[0-2]/Q[1-4]/S[12]/W[0-5][0-9])(-(0[1-9]/[12][0-9]/3[01]))?)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: OECD Data Explorer, https://data-explorer.oecd.org/ (SDMX API https://sdmx.oecd.org/public/rest/). OECD terms: https://www.oecd.org/en/about/terms-co...",
  "availability_url": "https://sdmx.oecd.org/public/rest/availableconstraint/OECD.CTP.TPS,DSD_REV_COMP_OECD@DF_RSOECD,2.0/USA......?mode=exact&references=none",
  "content_hash": null,
  "dataflow_ref": "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD(2.0)",
  "dimensions": [
    {
      "id": "REF_AREA",
      "values": [
        "USA"
      ]
    }
  ],
  "end_period": null,
  "file_url": "https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_REV_COMP_OECD@DF_RSOECD,2.0/USA......",
  "hash_algorithm": null,
  "key": "USA......",
  "last_modified": "2025-12-09",
  "obs_count": 39867,
  "observed_at_ms": 1798476816525,
  "publication_id": "OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD(2.0)",
  "retrieved_at": "2026-12-28T16:53:36Z",
  "size_bytes": null,
  "start_period": null,
  "time_range": {
    "end": "2025-12-31",
    "start": "1955-01-01"
  },
  "version": "2.0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `obs_count` | Total number of observations available for the selected dataflow segment. |
| `version` | Resolved version number of the target dataflow. |
| `dimensions[].id` | Dimension identifier in the dataflow structure, such as REF_AREA or MEASURE. |
| `dimensions[].values[]` | Code values present with data for the given dimension under the active filter. |
| `time_range.start` | Earliest date with observations in the selected segment, formatted as YYYY-MM-DD. |
| `time_range.end` | Latest date with observations in the selected segment, formatted as YYYY-MM-DD. |
| `file_url` | Direct URL to download the raw SDMX data file corresponding to the selection. |
| `last_modified` | Upstream modification date of the data segment, formatted as YYYY-MM-DD. |
| `content_hash` | Canonical SHA-256 hash of the segment CSV when include_hash is set to true, or null. |

### Notes

- Prefer using `filters` rather than `key` to avoid dimension position misalignment.
- The `include_hash` option downloads the data segment to compute a hash and is limited to selections with fewer than 50,000 observations.
- Compare returned values against previous requests before pulling observations with [sdmx-oecd/records-list](records-list.md).
- Data comes from OECD Data Explorer SDMX API and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sdmx-oecd/source-status.json`](../../../catalog/models/sdmx-oecd/source-status.json) · Store page: https://www.sandbase.ai/model/sdmx-oecd/source-status
