# Federal Register Document Details API: pricing, parameters and code examples

`federalregister/get-document` · data API · Federal Register · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/federal-register.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=federalregister%2Fget-document#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Deadlines and full metadata for a document found by `search_documents`, `issue_toc` or `public_inspection_current`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=federalregister%2Fget-document#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=federalregister%2Fget-document#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "federalregister/get-document", "document_number": "97-34224"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('federalregister/get-document', {'document_number': '97-34224'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("federalregister/get-document", {
  "document_number": "97-34224"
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
	result, err := c.Run(ctx, "federalregister/get-document", sandbase.Params{
		"document_number": "97-34224",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/federalregister/get-document` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `document_number` | string | yes | Federal Register document number, e.g. `2026-20660`. Pattern: ^[0-9]{2,4}-[0-9A-Za-z]{1,12}$.  |

## Details

This API retrieves full metadata for a single Federal Register publication using its unique document number. It returns the document title, type, issuing agencies, abstract, regulatory citations, comment deadlines, docket details, and download URLs across multiple file formats.

### Use cases

- Check public comment deadlines and effective dates for a proposed or final rule.
- Retrieve direct URLs to official PDF, XML, raw text, and HTML versions of a published document.
- Track public feedback metrics such as regulations.gov comment counts and Federal Register page views.
- Extract Code of Federal Regulations (CFR) parts and titles affected by a specific regulatory action.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/federalregister/get-document" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"document_number": "2026-20660"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `document_number` | string | Yes | Federal Register document number, e.g. `2026-20660`. Pattern: ^[0-9]{2,4}-[0-9A-Za-z]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract": "This rule proposes new fees for Optional Practical Training (OPT) to combat fraud, strengthen the integrity of the immigration system, and protect U.S. worke...",
  "action": "Notice of proposed rulemaking (NPRM).",
  "agencies": [
    {
      "id": 227,
      "name": "Homeland Security Department",
      "parent_id": null,
      "raw_name": "DEPARTMENT OF HOMELAND SECURITY",
      "slug": "homeland-security-department",
      "url": "https://www.federalregister.gov/agencies/homeland-security-department"
    }
  ],
  "body_html_url": "https://www.federalregister.gov/documents/full_text/html/2026/10/08/2026-20660.html",
  "cfr_references": [
    {
      "chapter": null,
      "citation_url": null,
      "part": "214",
      "title": 8
    }
  ],
  "citation": "91 FR 64566",
  "comment_url": null,
  "comments_close_on": "2026-11-09",
  "correction_of": null,
  "corrections": [],
  "dates": "Comments must be received on or before November 9, 2026. Information collection comment period: Comments on the information collection described in the Paper...",
  "disposition_notes": null,
  "docket_ids": [
    "DHS Docket No. ICEB-2026-0100"
  ],
  "dockets": [
    {
      "agency_name": "ICEB",
      "documents": [
        {
          "allow_late_comments": false,
          "comment_count": 8768,
          "comment_end_date": "2026-11-10",
          "comment_start_date": "2026-10-07",
          "comment_url": "https://www.regulations.gov/commenton/ICEB-2026-0100-0001",
          "id": "ICEB-2026-0100-0001",
          "open_for_comment": false
        }
      ],
      "id": "ICEB-2026-0100",
      "supporting_documents_count": 0,
      "title": "Optional Practical Training Fees"
    }
  ],
  "document_number": "2026-20660",
  "effective_on": null,
  "end_page": 64600,
  "executive_order_notes": null,
  "executive_order_number": null,
  "full_text_xml_url": "https://www.federalregister.gov/documents/full_text/xml/2026/10/08/2026-20660.xml",
  "html_url": "https://www.federalregister.gov/documents/2026/10/08/2026-20660/optional-practical-training-fees",
  "images": [
    {
      "identifier": "EP08OC26.031",
      "large": "https://img.federalregister.gov/EP08OC26.031/EP08OC26.031_large.png",
      "medium": "https://img.federalregister.gov/EP08OC26.031/EP08OC26.031_medium.png",
      "original_size": "https://img.federalregister.gov/EP08OC26.031/EP08OC26.031_original_size.png"
    }
  ],
  "json_url": "https://www.federalregister.gov/api/v1/documents/2026-20660?publication_date=2026-10-08",
  "mods_url": "https://www.govinfo.gov/metadata/granule/FR-2026-10-08/2026-20660/mods.xml",
  "not_received_for_publication": null,
  "observed_at_ms": 1798437641619,
  "page_length": 35,
  "page_views": {
    "count": 49834,
    "last_updated": "2026-12-28 00:15:04 -0500"
  },
  "pdf_url": "https://www.govinfo.gov/content/pkg/FR-2026-10-08/pdf/2026-20660.pdf",
  "president": null,
  "presidential_document_number": null,
  "proclamation_number": null,
  "public_inspection_pdf_url": "https://public-inspection.federalregister.gov/2026-20660.pdf?1791377120",
  "publication_date": "2026-10-08",
  "raw_text_url": "https://www.federalregister.gov/documents/full_text/text/2026/10/08/2026-20660.txt",
  "regulation_id_numbers": [
    "1653-AB01"
  ],
  "regulations_dot_gov_info": {
    "checked_regulationsdotgov_at": "2026-11-11T09:55:04Z",
    "comments_count": 8768,
    "comments_url": "https://www.regulations.gov/docketBrowser?rpp=50&so=DESC&sb=postedDate&po=0&dct=PS&D=ICEB-2026-0100",
    "docket_id": "ICEB-2026-0100",
    "document_id": "ICEB-2026-0100-0001",
    "regulation_id_number": "1653-AB01",
    "supporting_documents_count": 0,
    "title": "Optional Practical Training Fees"
  },
  "regulations_dot_gov_url": null,
  "significant": null,
  "signing_date": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `document_number` | The unique Federal Register document identifier matching the request. |
| `citation` | The official volume and page citation in the Federal Register, formatted as volume FR start_page (e.g., '91 FR 64566'). |
| `type` | The category of document published, such as 'Proposed Rule', 'Rule', or 'Notice'. |
| `agencies[].name` | The standard name of an issuing government department or sub-agency. |
| `comments_close_on` | The public comment submission deadline in YYYY-MM-DD date format, or null if not applicable. |
| `cfr_references[].part` | The specific part number within the referenced Code of Federal Regulations title. |
| `dockets[].documents[].comment_count` | The integer count of submitted comments recorded on regulations.gov for the associated docket document. |
| `pdf_url` | Direct URL to download the official published PDF file from govinfo.gov. |
| `page_views.count` | Total recorded page views for this document on federalregister.gov as of the last update time. |

### Notes

- The `document_number` parameter must match the pattern `^[0-9]{2,4}-[0-9A-Za-z]{1,12}$` (e.g., `2026-20660`).
- Fields like `effective_on`, `comments_close_on`, and `comment_url` return `null` when a document does not accept public feedback or does not specify effective dates.
- You can find valid document numbers using [federalregister/search-documents](search-documents.md) or [federalregister/issue-toc](issue-toc.md).
- Data comes from Federal Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/federalregister/get-document.json`](../../../catalog/models/federalregister/get-document.json) · Store page: https://www.sandbase.ai/model/federalregister/get-document
