# NYC Open Data Property Records ACRIS Documents API: pricing, parameters and code examples

`data-cityofnewyork-us/property-records-acris-documents` · data API · NYC Open Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nyc-open-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-acris-documents#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Sales and deed history, mortgages and other recorded instruments for a parcel by BBL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=data-cityofnewyork-us%2Fproperty-records-acris-documents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=data-cityofnewyork-us%2Fproperty-records-acris-documents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-cityofnewyork-us/property-records-acris-documents", "bbl": "1-835-41"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('data-cityofnewyork-us/property-records-acris-documents', {'bbl': '1-835-41'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("data-cityofnewyork-us/property-records-acris-documents", {
  "bbl": "1-835-41"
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
	result, err := c.Run(ctx, "data-cityofnewyork-us/property-records-acris-documents", sandbase.Params{
		"bbl": "1-835-41",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/data-cityofnewyork-us/property-records-acris-documents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bbl` | string | yes | Borough-Block-Lot: the 10-digit form `1008350041` (borough 1-5, 5-digit block, 4-digit lot) or `1-835-41` / `1/835/41`.  |
| `limit` | number |  | Legals rows per page (1-100, default 25).  |
| `cursor` | string |  | Row offset to resume from: the `next_cursor` of the previous page. Pattern: ^[0-9]{1,9}$.  |
| `doc_type` | string |  | ACRIS document type code to keep, e.g. `DEED`, `MTGE`, `AGMT`, `SAT`, `UCC1`. Case-insensitive. Pattern: ^[A-Za-z0-9 ,&/._-]+$.  |

## Details

This API retrieves recorded real property documents from the NYC Automated City Register Information System (ACRIS) for a specific tax lot, ordered newest first. It requires a Borough-Block-Lot (BBL) identifier and accepts optional pagination settings and document type filters. Results include recording dates, document classifications, financial amounts, City Register File Numbers (CRFN), and parcel metadata.

### Use cases

- Trace the chain of title and transfer history for a NYC parcel using its BBL.
- Identify open and satisfied mortgages or liens recorded against a property.
- Filter for deed recordings to calculate historic sales transaction values.
- Obtain direct ACRIS document identifiers and URLs to inspect official recorded instruments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/data-cityofnewyork-us/property-records-acris-documents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbl": "1008350041"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbl` | string | Yes | Borough-Block-Lot: the 10-digit form `1008350041` (borough 1-5, 5-digit block, 4-digit lot) or `1-835-41` / `1/835/41`. |
| `cursor` | string | No | Row offset to resume from: the `next_cursor` of the previous page. Pattern: ^[0-9]{1,9}$. |
| `doc_type` | string | No | ACRIS document type code to keep, e.g. `DEED`, `MTGE`, `AGMT`, `SAT`, `UCC1`. Case-insensitive. Pattern: ^[A-Za-z0-9 ,&/._-]+$. |
| `limit` | number | No | Legals rows per page (1-100, default 25). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "acris_search_url": "https://a836-acris.nyc.gov/DS/DocumentSearch/BBL?borough=1&block=835&lot=41",
  "bbl": "1008350041",
  "block": 835,
  "borough": 1,
  "count": 25,
  "data_last_modified": "Wed, 09 Dec 2026 14:37:35 GMT",
  "doc_type_filter": null,
  "documents": [
    {
      "acris_url": "https://a836-acris.nyc.gov/DS/DocumentSearch/DocumentDetail?doc_id=2024062700832001",
      "crfn": "2024000183735",
      "doc_type": "AGMT",
      "document_amount_usd": 0,
      "document_date": "2024-05-30",
      "document_id": "2024062700832001",
      "master_found": true,
      "parcels": [
        {
          "air_rights": false,
          "bbl": "1008350041",
          "block": 835,
          "borough": 1,
          "easement": false,
          "good_through_date": "2024-07-31",
          "lot": 41,
          "partial_lot": "E",
          "property_type": "CC",
          "street_name": "W 33RD ST",
          "street_number": "33",
          "subterranean_rights": false,
          "unit": "1801"
        }
      ],
      "percent_transferred": 0,
      "recorded_borough": 1,
      "recorded_datetime": "2024-07-18"
    }
  ],
  "limit": 25,
  "lot": 41,
  "next_cursor": "25",
  "observed_at_ms": 1798441464933,
  "offset": 0,
  "source_urls": [
    "https://data.cityofnewyork.us/resource/8h5j-fqxa.json?borough=1&block=835&lot=41&%24order=starts_with%28document_id%2C+%27FT_%27%29+ASC%2C+starts_with%28docu..."
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `bbl` | The 10-digit Borough-Block-Lot identifier for the queried tax lot. |
| `next_cursor` | The row offset string to pass into the cursor parameter of the next request for pagination. |
| `documents[].document_id` | The unique ACRIS document identifier, typically date-prefixed or formatted as a legacy reel/page code. |
| `documents[].doc_type` | The short ACRIS code classifying the instrument, such as DEED, MTGE, AGMT, or RPTT. |
| `documents[].crfn` | The City Register File Number assigned to the document upon official recording. |
| `documents[].document_amount_usd` | The financial consideration or mortgage principal recorded for the instrument, in USD. |
| `documents[].recorded_datetime` | The date when the document was recorded by the City Register, formatted as YYYY-MM-DD. |
| `documents[].percent_transferred` | The percentage of property ownership transferred by the instrument, expressed as an integer from 0 to 100. |
| `documents[].parcels[].property_type` | The ACRIS property classification code for the associated parcel, such as CC for commercial condo or OF for office. |
| `documents[].acris_url` | A direct URL to view the official document details on the public NYC ACRIS portal. |

### Notes

- Accepts the 10-digit standard BBL string (e.g., '1008350041') or hyphen/slash-delimited versions ('1-835-41').
- Pagination advances by row offset into the legal records; filtering by `doc_type` occurs per page, which can yield fewer results than `limit` even when `next_cursor` is present.
- To view document parties such as grantors and grantees or full document type definitions, use [data-cityofnewyork-us/property-records-acris-document](property-records-acris-document.md) with the `document_id`.
- A valid tax lot with no recorded documents returns an empty documents array, whereas a BBL not recognized by ACRIS or PLUTO returns a not_found status.
- Data comes from NYC Open Data and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/data-cityofnewyork-us/property-records-acris-documents.json`](../../../catalog/models/data-cityofnewyork-us/property-records-acris-documents.json) · Store page: https://www.sandbase.ai/model/data-cityofnewyork-us/property-records-acris-documents
