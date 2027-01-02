# Socrata Dataset Records API: pricing, parameters and code examples

`socrata/query-dataset` · data API · Socrata · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/socrata.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=socrata%2Fquery-dataset#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Any question that needs actual records or aggregates from an open-data dataset (permit lookups by address or number, inspection results, 311 requests by type, counts by category).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=socrata%2Fquery-dataset#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=socrata%2Fquery-dataset#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "socrata/query-dataset", "dataset_id": "ydr8-5enu", "portal": "https://data.cityofchicago.org"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('socrata/query-dataset', {'dataset_id': 'ydr8-5enu', 'portal': 'https://data.cityofchicago.org'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("socrata/query-dataset", {
  "dataset_id": "ydr8-5enu",
  "portal": "https://data.cityofchicago.org"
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
	result, err := c.Run(ctx, "socrata/query-dataset", sandbase.Params{
		"dataset_id": "ydr8-5enu",
		"portal": "https://data.cityofchicago.org",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/socrata/query-dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Full-text search across the dataset's text columns.  |
| `group` | string |  | SoQL $group, e.g. `permit_type` (with an aggregate in select).  |
| `limit` | number |  | Rows per page (1-1000). A page is also cut at about 1 MB of row data; continue from next_offset.  |
| `order` | string |  | SoQL $order, e.g. `issue_date DESC`. Defaults to the row id `:id` for stable paging (none for aggregates).  |
| `where` | string |  | SoQL $where without the keyword. String literals in single quotes ('O''Hare' escapes a quote). E.g. `issue_date >= '2024-01-01' AND permit_type = 'PERMIT - NEW CONSTRUCTION'`, `within_circle(location, 41.88, -87.63,…  |
| `offset` | number |  | Row offset (next_offset of the previous page).  |
| `portal` | string | yes | The portal: its hostname (data.cityofchicago.org, data.ny.gov, www.dallasopendata.com) or any URL on it. Must be a Socrata domain served by the Socrata Discovery API (US or EU region); anything else fails with…  |
| `select` | string |  | SoQL $select without the keyword: columns, aliases, aggregates. E.g. `permit_, permit_type, issue_date` or `permit_type, count(*) AS n`.  |
| `dataset_id` | string | yes | The dataset's Socrata 4x4 id (for example ydr8-5enu, from search_datasets) or a dataset URL on the same portal: /d/<id>, /<Category>/<Name>/<id>, /resource/<id>.json.  |

## Details

Queries tabular records and aggregated metrics from any Socrata open-data portal using SoQL. It requires a valid Socrata portal domain and a 4x4 dataset identifier, with optional parameters for filtering, sorting, grouping, and field selection. Results include matching rows formatted as published, column metadata, and pagination offsets.

### Use cases

- Look up building permits or inspection records for a specific street address.
- Aggregate and count monthly 311 service requests grouped by incident type.
- Filter public safety incident reports within a spatial bounding box or radius using coordinate functions.
- Extract historical city expenditure or contract line items matching full-text keyword queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/socrata/query-dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataset_id": "ydr8-5enu", "portal": "data.cityofchicago.org"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dataset_id` | string | Yes | The dataset's Socrata 4x4 id (for example ydr8-5enu, from search_datasets) or a dataset URL on the same portal: /d/<id>, /<Category>/<Name>/<id>, /resource/<id>.json. |
| `group` | string | No | SoQL $group, e.g. `permit_type` (with an aggregate in select). |
| `limit` | number | No | Rows per page (1-1000). A page is also cut at about 1 MB of row data; continue from next_offset. |
| `offset` | number | No | Row offset (next_offset of the previous page). |
| `order` | string | No | SoQL $order, e.g. `issue_date DESC`. Defaults to the row id `:id` for stable paging (none for aggregates). |
| `portal` | string | Yes | The portal: its hostname (data.cityofchicago.org, data.ny.gov, www.dallasopendata.com) or any URL on it. Must be a Socrata domain served by the Socrata Discovery API (US or EU region); anything else fails with invalid_input not_socrata_portal before the host is contacted. |
| `q` | string | No | Full-text search across the dataset's text columns. |
| `select` | string | No | SoQL $select without the keyword: columns, aliases, aggregates. E.g. `permit_, permit_type, issue_date` or `permit_type, count(*) AS n`. |
| `where` | string | No | SoQL $where without the keyword. String literals in single quotes ('O''Hare' escapes a quote). E.g. `issue_date >= '2024-01-01' AND permit_type = 'PERMIT - NEW CONSTRUCTION'`, `within_circle(location, 41.88, -87.63, 500)`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "columns": [
    {
      "datatype": "text",
      "field_name": "id"
    }
  ],
  "count": 100,
  "data_last_modified": "Sat, 26 Dec 2026 13:21:29 GMT",
  "dataset_id": "ydr8-5enu",
  "limit": 100,
  "next_offset": 100,
  "observed_at_ms": 1798441651045,
  "offset": 0,
  "portal": "data.cityofchicago.org",
  "rows": [
    {
      "application_start_date": "2013-11-27T00:00:00.000",
      "building_fee_paid": "400",
      "building_fee_subtotal": "400",
      "building_fee_unpaid": "0",
      "building_fee_waived": "0",
      "census_tract": "20301",
      "community_area": "2",
      "contact_1_city": "AURORA",
      "contact_1_name": "ADVANCED ELEVATOR CO.",
      "contact_1_state": "IL",
      "contact_1_type": "CONTRACTOR-ELEVATOR",
      "contact_1_zipcode": "60506-",
      "contact_2_city": "CHICAGO",
      "contact_2_name": "CJE SENIOR LIFE",
      "contact_2_state": "ILL",
      "contact_2_type": "OWNER",
      "contact_2_zipcode": "60645",
      "id": "2521984",
      "issue_date": "2013-11-27T00:00:00.000",
      "latitude": "42.01179630061113",
      "location": {
        "coordinates": [
          -87.706932473103
        ],
        "type": "Point"
      },
      "longitude": "-87.70693247310275",
      "other_fee_paid": "0",
      "other_fee_subtotal": "0",
      "other_fee_unpaid": "0",
      "other_fee_waived": "0",
      "permit_": "100519281",
      "permit_type": "PERMIT - ELEVATOR EQUIPMENT",
      "pin_list": "1036100016",
      "processing_time": "0",
      "reported_cost": "204597",
      "review_type": "CONVEYANCE DEVICE PERMIT",
      "street_direction": "W",
      "street_name": "TOUHY AVE",
      "street_number": "3101",
      "subtotal_paid": "400",
      "subtotal_unpaid": "0",
      "subtotal_waived": "0",
      "total_fee": "400",
      "ward": "50"
    }
  ],
  "source_url": "https://data.cityofchicago.org/resource/ydr8-5enu.json?%24order=%3Aid&%24limit=100"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `columns` | List of schema descriptors for the columns returned in the query output. |
| `columns[].field_name` | The API identifier for the dataset column. |
| `columns[].datatype` | The Socrata data type for the field, such as text. |
| `count` | The number of rows returned in the current response page. |
| `data_last_modified` | Timestamp indicating when the dataset was last updated on the portal, formatted as an HTTP date string. |
| `next_offset` | The offset index to use in subsequent requests to retrieve the next page of rows. |
| `rows` | List of matching data records represented as key-value objects. |
| `rows[].location` | GeoJSON geometry object indicating spatial coordinates for the record. |
| `source_url` | The direct SODA 2.1 resource endpoint URL constructed to execute the query on the remote portal. |

### Notes

- Locate portal hostnames and dataset 4x4 IDs using [socrata/search-datasets](search-datasets.md), and verify exact field names with [socrata/describe-dataset](describe-dataset.md).
- Paging accepts a limit between 1 and 1000 rows, but pages also automatically cut off at approximately 1 MB of data; use next_offset to request subsequent batches.
- Numbers and dates are returned as strings, and spatial coordinates are formatted as GeoJSON objects.
- Query filters that yield no matching rows return an HTTP 200 response with an empty rows list.
- Data comes from Socrata open-data portals and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/socrata/query-dataset.json`](../../../catalog/models/socrata/query-dataset.json) · Store page: https://www.sandbase.ai/model/socrata/query-dataset
