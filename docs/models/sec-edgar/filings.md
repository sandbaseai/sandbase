# SEC EDGAR Filings API (sec-edgar/filings): pricing, parameters and code examples

`sec-edgar/filings` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sec-edgar.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sec-edgar%2Ffilings#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

List a filer's EDGAR filings newest first, filtered by form type (10-K, 10-Q, 8-K, S-1, 13F-HR, 4, DEF 14A ...) and filing date.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Ffilings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sec-edgar%2Ffilings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/filings", "cik": "320193"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/filings', {'cik': '320193'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sec-edgar/filings", {
  "cik": "320193"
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
	result, err := c.Run(ctx, "sec-edgar/filings", sandbase.Params{
		"cik": "320193",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sec-edgar/filings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `cik` | string |  | SEC Central Index Key, with or without leading zeros.  |
| `from` | string |  | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `name` | string |  | Filer name; the best EDGAR typeahead match is used.  |
| `forms` | array |  | Form types to keep, exact match (case-insensitive). Empty keeps every form.  |
| `limit` | number |  | Limit.  |
| `ticker` | string |  | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$.  |
| `include_amendments` | boolean |  | Also keep /A amendments of the requested forms.  |

## Details

This API returns a list of SEC EDGAR filings for a specified company ordered from newest to oldest, including accession numbers, filing dates, and direct links to primary documents. Filers can be identified by Central Index Key (CIK), exchange ticker, or company name. Results can be filtered by form type, date range, and whether to include amended filings.

### Use cases

- Retrieving a company's historical annual (10-K) and quarterly (10-Q) reports across specific fiscal years.
- Monitoring recent Form 4 insider transaction filings for corporate officers and institutional owners.
- Tracking material corporate events by pulling Form 8-K filings and reviewing associated event items.
- Extracting direct URLs to primary documents and XBRL files for automated ingestion pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/filings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cik` | string | No | SEC Central Index Key, with or without leading zeros. |
| `forms` | array<string> | No | Form types to keep, exact match (case-insensitive). Empty keeps every form. |
| `from` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `include_amendments` | boolean | No | Also keep /A amendments of the requested forms. |
| `limit` | number | No | Limit. |
| `name` | string | No | Filer name; the best EDGAR typeahead match is used. |
| `ticker` | string | No | Exchange ticker as EDGAR lists it (BRK-B or BRK.B both work). Pattern: ^[A-Za-z0-9.\-]{1,12}$. |
| `to` | string | No | Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": {
    "cik": "0000320193",
    "name": "Apple Inc.",
    "tickers": [
      "AAPL"
    ]
  },
  "count": 25,
  "filings": [
    {
      "acceptance_datetime": "2026-12-10T23:30:25.000Z",
      "accession_number": "0001140361-26-047716",
      "act": null,
      "cik": "0000320193",
      "file_number": null,
      "filing_date": "2026-12-10",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm",
      "film_number": null,
      "form": "4",
      "is_inline_xbrl": false,
      "is_xbrl": false,
      "items": [],
      "primary_document": "xslF345X06/form4.xml",
      "primary_document_description": "FORM 4",
      "primary_document_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/xslF345X06/form4.xml",
      "report_date": "2026-12-08",
      "size_bytes": 4822,
      "source_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126047716/0001140361-26-047716-index.htm"
    }
  ],
  "observed_at_ms": 1797128954221,
  "query": {
    "forms": [],
    "from": null,
    "include_amendments": false,
    "limit": 25,
    "to": null
  },
  "source_url": "https://data.sec.gov/submissions/CIK0000320193.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company.cik` | The 10-digit SEC Central Index Key identifying the filer, formatted with leading zeros. |
| `company.name` | The official registered name of the filing entity. |
| `count` | The total number of filing records returned in the current response. |
| `filings[].accession_number` | The unique SEC-assigned accession number for the submission. |
| `filings[].filing_date` | The date the filing was officially accepted by the SEC in YYYY-MM-DD format. |
| `filings[].form` | The SEC form designation, such as 4, 8-K, 10-Q, or 10-K. |
| `filings[].primary_document_url` | The full HTTPS URL pointing directly to the primary filing document. |
| `filings[].is_inline_xbrl` | A boolean indicating whether the submission includes Inline XBRL data. |
| `filings[].size_bytes` | The size of the primary document file in bytes. |

### Notes

- Filers can be targeted using a `cik`, exchange `ticker` (such as AAPL or BRK-B), or entity `name`.
- The `from` and `to` date parameters require the YYYY-MM-DD format.
- Setting `include_amendments` to true includes /A amended versions of forms specified in the `forms` array.
- For full document content and metadata for a specific accession number, use [sec-edgar/filing](filing.md).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/filings.json`](../../../catalog/models/sec-edgar/filings.json) · Store page: https://www.sandbase.ai/model/sec-edgar/filings
