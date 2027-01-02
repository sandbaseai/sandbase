# OECD Observations API: pricing, parameters and code examples

`oecd/get-observations` · data API · OECD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/oecd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=oecd%2Fget-observations#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

To read the numbers: crude steel capacity by country and year, China's exports of HS 721049 to given partners (BIMTS, values in USD millions), Economic Outlook GDP growth.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=oecd%2Fget-observations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=oecd%2Fget-observations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oecd/get-observations", "agency_id": "OECD.ITF", "dataflow_id": "DSD_TRENDS@DF_TRENDS"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oecd/get-observations', {'agency_id': 'OECD.ITF', 'dataflow_id': 'DSD_TRENDS@DF_TRENDS'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("oecd/get-observations", {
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
	result, err := c.Run(ctx, "oecd/get-observations", sandbase.Params{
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

Same call via the path form: `POST /v1/api/oecd/get-observations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `key` | string |  | SDMX key in the dataflow's key_template order, for example `CHN.USA+VNM+MEX.X...HS17_721049...` or `CHN+IND.A...`; omit or `all` for every series (page through with cursor). Pattern: ^[A-Za-z0-9_.@+*\-]*$.  |
| `cursor` | string |  | `next_cursor` from the previous window.  |
| `version` | string |  | Dataflow version such as 1.0, or `latest` (default). Pattern: ^(latest\|[0-9]+(\.[0-9]+)*)$.  |
| `agency_id` | string | yes | SDMX agency of the dataflow, as returned by search_datasets (for example OECD.SDD.TPS). Pattern: ^[A-Za-z0-9_.\-]{1,128}$.  |
| `page_size` | number |  | Observations per window (1-6000).  |
| `end_period` | string |  | Last period.  |
| `dataflow_id` | string | yes | Dataflow id, as returned by search_datasets (for example DSD_BIMTS_6D@DF_BIMTS_HS2017_6D). Pattern: ^[A-Za-z0-9_.@\-]{1,128}$.  |
| `start_period` | string |  | First period, for example 2019, 2019-Q1 or 2019-03.  |
| `last_n_observations` | number |  | Only the latest n observations per series.  |

## Details

This endpoint returns flattened observation data from an OECD dataflow, including measured values, observation status, and dimensional metadata. Requests require an SDMX `agency_id` and `dataflow_id`, and can be filtered by SDMX series keys, date ranges, or observation count limits.

### Use cases

- Retrieve annual crude steel manufacturing capacity by country.
- Track China's bilateral export values for specific Harmonized System commodity codes.
- Extract quarterly GDP growth figures from the Economic Outlook dataflow.
- Download historical trade flow records aggregated in US dollars across multiple partner countries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oecd/get-observations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"agency_id": "OECD.SDD.TPS", "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency_id` | string | Yes | SDMX agency of the dataflow, as returned by search_datasets (for example OECD.SDD.TPS). Pattern: ^[A-Za-z0-9_.\-]{1,128}$. |
| `cursor` | string | No | `next_cursor` from the previous window. |
| `dataflow_id` | string | Yes | Dataflow id, as returned by search_datasets (for example DSD_BIMTS_6D@DF_BIMTS_HS2017_6D). Pattern: ^[A-Za-z0-9_.@\-]{1,128}$. |
| `end_period` | string | No | Last period. |
| `key` | string | No | SDMX key in the dataflow's key_template order, for example `CHN.USA+VNM+MEX.X...HS17_721049...` or `CHN+IND.A...`; omit or `all` for every series (page through with cursor). Pattern: ^[A-Za-z0-9_.@+*\-]*$. |
| `last_n_observations` | number | No | Only the latest n observations per series. |
| `page_size` | number | No | Observations per window (1-6000). |
| `start_period` | string | No | First period, for example 2019, 2019-Q1 or 2019-03. |
| `version` | string | No | Dataflow version such as 1.0, or `latest` (default). Pattern: ^(latest/[0-9]+(\.[0-9]+)*)$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agency_id": "OECD.SDD.TPS",
  "data_explorer_url": "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_BIMTS@DF_BIMTS_HS2017_4D&df[ag]=OECD.SDD.TPS&df[vs]=1.0",
  "dataflow_id": "DSD_BIMTS@DF_BIMTS_HS2017_4D",
  "dataset_attributes": {},
  "dimensions": [
    {
      "id": "REF_AREA",
      "name": "Reference area",
      "value_count": 1
    }
  ],
  "end_period": null,
  "key": "all",
  "last_n_observations": null,
  "name": "Balanced international merchandise trade statistics (BIMTS) - HS2017-4D",
  "next_cursor": "1000",
  "observations": [
    {
      "attributes": {
        "DECIMALS": {
          "code": "2",
          "name": "Two"
        },
        "METHODOLOGY_TYPE": {
          "code": "AG",
          "name": "Aggregation"
        },
        "OBS_STATUS": {
          "code": "E",
          "name": "Estimated value"
        },
        "UNIT_MULT": {
          "code": "6",
          "name": "Millions"
        }
      },
      "dimensions": {
        "ADJUSTMENT": {
          "code": "B",
          "name": "Balanced value"
        },
        "COUNTERPART_AREA": {
          "code": "W",
          "name": "World"
        },
        "FREQ": {
          "code": "A",
          "name": "Annual"
        },
        "PRODUCT_CPA": {
          "code": "_Z",
          "name": "Not applicable"
        },
        "PRODUCT_HS": {
          "code": "HS17_7304",
          "name": "Tubes, pipes and hollow profiles, seamless, of iron (other than cast iron) or steel"
        },
        "PRODUCT_TYPE": {
          "code": "C",
          "name": "Commodities"
        },
        "REF_AREA": {
          "code": "WXD",
          "name": "Rest of the world"
        },
        "TRADE_FLOW": {
          "code": "X",
          "name": "Exports"
        },
        "UNIT_MEASURE": {
          "code": "USD_EXC",
          "name": "US dollars, exchange rate converted"
        }
      },
      "period_end": "2009-12-31T23:59:59",
      "period_start": "2009-01-01T00:00:00",
      "series_key": "WXD.W.X.C._Z.HS17_7304.A.USD_EXC.B",
      "time_period": "2009",
      "value": 2.82370375912014
    }
  ],
  "observed_at_ms": 1798475044202,
  "returned": 1000,
  "source_messages": [],
  "source_url": "https://sdmx.oecd.org/sti-public/rest/data/OECD.SDD.TPS,DSD_BIMTS@DF_BIMTS_HS2017_4D,1.0/all?dimensionAtObservation=AllDimensions",
  "space": "sti-public",
  "start_period": null,
  "version": "1.0",
  "window": {
    "end": 999,
    "start": 0,
    "total": 286523484
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `dataflow_id` | Identifier of the dataflow returning observations. |
| `next_cursor` | Cursor string to supply in the subsequent request to fetch the next page of observations. |
| `window.total` | Total count of observations matching the query across all pages. |
| `observations[].value` | The recorded numeric value of the observation. |
| `observations[].time_period` | Time period identifier for the observation, such as a four-digit year, quarter, or month. |
| `observations[].period_start` | ISO 8601 timestamp marking the beginning of the observation interval. |
| `observations[].series_key` | Dot-separated SDMX dimension codes identifying the specific time series. |
| `observations[].dimensions` | Key-value map of dimension identifiers to their respective code and descriptive name. |
| `observations[].attributes` | Observation-level metadata such as unit multipliers, decimal precision, and estimation status codes. |

### Notes

- Find valid `agency_id` and `dataflow_id` values using [oecd/search-datasets](search-datasets.md), and inspect allowable dimension codes using [oecd/list-codes](list-codes.md).
- Filter series using the `key` parameter by supplying dimension codes in sequence separated by dots, using `+` between multiple codes per dimension and leaving blank positions for all values.
- Responses are paginated in windows between 1 and 6,000 records via `page_size`, returning `next_cursor` when additional records exist.
- Data comes from OECD data and publications and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oecd/get-observations.json`](../../../catalog/models/oecd/get-observations.json) · Store page: https://www.sandbase.ai/model/oecd/get-observations
