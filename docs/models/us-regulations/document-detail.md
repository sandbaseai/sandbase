# US Regulations Federal Register Document Details API: pricing, parameters and code examples

`us-regulations/document-detail` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fdocument-detail#inspect)

**Price:** $0.001667 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata, regulatory citations, and full-text links for a single Federal Register filing using its document number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001667 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001667)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fdocument-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fdocument-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/document-detail", "document_number": "https://www.federalregister.gov/documents/2026/01/01/2026-05162"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/document-detail', {'document_number': 'https://www.federalregister.gov/documents/2026/01/01/2026-05162'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/document-detail", {
  "document_number": "https://www.federalregister.gov/documents/2026/01/01/2026-05162"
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
	result, err := c.Run(ctx, "us-regulations/document-detail", sandbase.Params{
		"document_number": "https://www.federalregister.gov/documents/2026/01/01/2026-05162",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/document-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `document_number` | string | yes | A Federal Register document number such as 2026-05162, from the rows of search, or its federalregister.gov link. An unknown number returns an empty result.  |

## Details

This endpoint returns detailed metadata for a Federal Register document, including effective dates, CFR parts, agency names, and document links. It requires a Federal Register document number or federalregister.gov document URL. The output includes direct links to web text and official PDF files.

### Use cases

- Track changes to Code of Federal Regulations sections impacted by specific regulatory rules.
- Retrieve official GovInfo PDF links for compliance record-keeping.
- Extract agency names, RIN numbers, and docket IDs to map regulatory agency workflows.
- Check the effective dates and action summaries of newly announced federal rules.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/document-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"document_number": "2026-05162"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `document_number` | string | Yes | A Federal Register document number such as 2026-05162, from the rows of search, or its federalregister.gov link. An unknown number returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "document_detail",
  "platform": "us_regulations",
  "results": {
    "action_text": "Final rule.",
    "agencies": [
      "Transportation Department"
    ],
    "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
    "body_html_url": "https://www.federalregister.gov/documents/full_text/html/2026/03/17/2026-05162.html",
    "cfr_references": [
      {
        "part": 402,
        "title": 33
      }
    ],
    "citation": "91 FR 12693",
    "dates_text": "This rule is effective March 17, 2026.",
    "doc_type": "Rule",
    "docket_ids": [],
    "document_number": "2026-05162",
    "effective_date": "2026-03-17",
    "is_official_legal_edition": false,
    "license": "US-Public-Domain",
    "page_count": 2,
    "pdf_url": "https://www.govinfo.gov/content/pkg/FR-2026-03-17/pdf/2026-05162.pdf",
    "platform": "us_regulations",
    "published_at": "2026-03-17",
    "regulation_ids": [
      "2135-AA60"
    ],
    "source": "federal_register",
    "summary": "The Great Lakes St. Lawrence Seaway Development Corporation (GLS) and the St. Lawrence Seaway Management Corporation (SLSMC) of Canada, under international a...",
    "title": "Tariff of Tolls",
    "topics": [
      "Vessels"
    ],
    "url": "https://www.federalregister.gov/documents/2026/03/17/2026-05162/tariff-of-tolls"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the Federal Register document. |
| `results.document_number` | The unique identifier assigned to the document. |
| `results.effective_date` | The date when the regulatory rule takes legal effect. |
| `results.action_text` | The regulatory action designation, such as a final rule or notice. |
| `results.agencies[]` | Federal departments and agencies responsible for the document. |
| `results.cfr_references[].part` | The specific Code of Federal Regulations part affected by the document. |
| `results.cfr_references[].title` | The Code of Federal Regulations title number cited in the document. |
| `results.pdf_url` | The direct link to the official GovInfo PDF version of the document. |
| `results.regulation_ids[]` | Regulation Identifier Numbers assigned to track the rulemaking process. |

### Notes

- The document_number parameter accepts standard identifiers like '2026-05162' or full federalregister.gov document URLs.
- Providing an unknown document number returns an empty result object.
- Returned web data is not an official legal edition; use pdf_url for the official legal text.

### Pricing

$0.001667 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/document-detail.json`](../../../catalog/models/us-regulations/document-detail.json) · Store page: https://www.sandbase.ai/model/us-regulations/document-detail
