# Socrata Describe Dataset API: pricing, parameters and code examples

`socrata/describe-dataset` · data API · Socrata · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/socrata.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=socrata%2Fdescribe-dataset#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Before query_dataset, to learn the exact field names and types for select/where/order, and to size a dataset.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=socrata%2Fdescribe-dataset#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=socrata%2Fdescribe-dataset#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "socrata/describe-dataset", "dataset_id": "ydr8-5enu", "portal": "https://data.cityofchicago.org"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('socrata/describe-dataset', {'dataset_id': 'ydr8-5enu', 'portal': 'https://data.cityofchicago.org'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("socrata/describe-dataset", {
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
	result, err := c.Run(ctx, "socrata/describe-dataset", sandbase.Params{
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

Same call via the path form: `POST /v1/api/socrata/describe-dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `portal` | string | yes | The portal: its hostname (data.cityofchicago.org, data.ny.gov, www.dallasopendata.com) or any URL on it. Must be a Socrata domain served by the Socrata Discovery API (US or EU region); anything else fails with…  |
| `dataset_id` | string | yes | The dataset's Socrata 4x4 id (for example ydr8-5enu, from search_datasets) or a dataset URL on the same portal: /d/<id>, /<Category>/<Name>/<id>, /resource/<id>.json.  |

## Details

This endpoint returns the schema, total row count, and descriptive metadata for a specific dataset hosted on a Socrata open-data portal. It requires the dataset's identifier or URL alongside the portal's domain name. You can use it to inspect field names and types before writing queries.

### Use cases

- Inspect column field names and datatypes to construct valid SoQL queries in [socrata/query-dataset](query-dataset.md).
- Determine the exact row count of a dataset to plan batch pagination or gauge table size.
- Check update timestamps such as `rows_updated_at` to verify if data has changed since the last fetch.
- Retrieve dataset ownership, license terms, and update frequency to assess data governance and source attribution.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/socrata/describe-dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataset_id": "ydr8-5enu", "portal": "data.cityofchicago.org"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dataset_id` | string | Yes | The dataset's Socrata 4x4 id (for example ydr8-5enu, from search_datasets) or a dataset URL on the same portal: /d/<id>, /<Category>/<Name>/<id>, /resource/<id>.json. |
| `portal` | string | Yes | The portal: its hostname (data.cityofchicago.org, data.ny.gov, www.dallasopendata.com) or any URL on it. Must be a Socrata domain served by the Socrata Discovery API (US or EU region); anything else fails with invalid_input not_socrata_portal before the host is contacted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://data.cityofchicago.org/resource/ydr8-5enu.json",
  "asset_type": "dataset",
  "attribution": "City of Chicago",
  "attribution_link": "http://www.cityofchicago.org",
  "category": "Buildings",
  "column_count": 123,
  "columns": [
    {
      "datatype": "text",
      "description": "Unique database record identifier",
      "field_name": "id",
      "name": "ID"
    }
  ],
  "created_at": "2011-09-30T12:00:08Z",
  "custom_fields": [
    {
      "field": "Changes and Other Historical Information Useful to Understanding This Dataset",
      "section": "Metadata",
      "value": "https://www.google.com/search?q=site:data.cityofchicago.org/stories+\"Related+dataset+ID+s\"+\"ydr8-5enu\""
    }
  ],
  "description": "Building permits issued by the City of Chicago from 2006 to the present, excluding permits that have been voided or revoked after issuance. Most types of per...",
  "id": "ydr8-5enu",
  "license": {
    "id": "SEE_TERMS_OF_USE",
    "name": "See Terms of Use",
    "terms_link": null
  },
  "metadata_url": "https://data.cityofchicago.org/api/views/ydr8-5enu.json",
  "name": "Building Permits",
  "observed_at_ms": 1798441651018,
  "permalink": "https://data.cityofchicago.org/d/ydr8-5enu",
  "portal": "data.cityofchicago.org",
  "provenance": "official",
  "publication_date": "2026-10-26T23:37:11Z",
  "row_count": 856155,
  "rows_updated_at": "2026-12-26T13:21:16Z",
  "tags": [
    "permits"
  ],
  "view_last_modified": "2026-11-30T19:52:17Z",
  "view_type": "tabular"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The 4x4 alphanumeric identifier assigned to the dataset on the Socrata portal. |
| `row_count` | The total number of rows currently stored in the dataset. |
| `column_count` | The total number of columns defined in the dataset schema. |
| `columns[].field_name` | The programmatic column identifier used in SoQL query parameters such as select, where, and order. |
| `columns[].datatype` | The Socrata data type for the column, such as text, number, or calendar_date. |
| `rows_updated_at` | An ISO 8601 UTC timestamp indicating when data rows were last added, deleted, or updated. |
| `custom_fields[].value` | The text content of a portal-specific metadata field, such as update frequency or owning department. |
| `license.name` | The formal name of the license governing reuse of the dataset. |

### Notes

- The `portal` parameter must resolve to a valid Socrata portal domain, or the request fails with an `invalid_input` error.
- The `dataset_id` accepts either the raw 4x4 identifier (e.g., `ydr8-5enu`, discoverable via [socrata/search-datasets](search-datasets.md)) or a full dataset URL from the target portal.
- Private datasets or nonexistent IDs return a `not_found` error.
- Data comes from Socrata open-data portals and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/socrata/describe-dataset.json`](../../../catalog/models/socrata/describe-dataset.json) · Store page: https://www.sandbase.ai/model/socrata/describe-dataset
