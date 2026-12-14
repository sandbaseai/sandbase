# USPTO Patent Document API: pricing, parameters and code examples

`uspto/patent-document` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a patent number, publication number or ppubs guid and need the record itself.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/patent-document", "number": "11234567"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/patent-document', {'number': '11234567'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/patent-document", {
  "number": "11234567"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/patent-document", sandbase.Params{
	"number": "11234567",
})
```

Same call via the path form: `POST /v1/api/uspto/patent-document` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `number` | string | yes | Patent number (11234567, RE48123, D912345), pre-grant publication number (20260278431 or 2026/0278431) or ppubs guid (US-11234567-B2).  |
| `include_full_text` | boolean |  | Also return `claims_html` and `description_html` (tens of kilobytes).  |

## Details

The USPTO Patent Document API returns bibliographic metadata and document content for a single US patent or pre-grant publication from Patent Public Search. It takes a patent number, publication number, or internal GUID, and can optionally include full-text HTML for claims and descriptions. The returned record includes assignee and inventor details, examiners, classifications, continuity data, and cited references.

### Use cases

- Extract patent bibliographic metadata such as assignees, filing dates, and classifications for competitive intelligence tracking.
- Fetch cited US and foreign references to reconstruct patent citation networks and prior art trails.
- Retrieve the full HTML text of claims and descriptions to analyze patent scope and perform text mining.
- Look up patent legal ownership and inventor locations following discoveries from a patent search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/patent-document" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"number": "11234567"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_full_text` | boolean | No | Also return `claims_html` and `description_html` (tens of kilobytes). |
| `number` | string | Yes | Patent number (11234567, RE48123, D912345), pre-grant publication number (20260278431 or 2026/0278431) or ppubs guid (US-11234567-B2). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abstract_html": "A vacuum cleaner tool having a brush head, a rotatable duct, and a hinge. The rotatable duct is configured to receive a hose or wand and rotates about the hi...",
  "applicants": [
    {
      "city": "Needham",
      "country": "US",
      "name": "SharkNinja Operating, LLC",
      "state": "MA"
    }
  ],
  "application_filing_date": "2018-08-30T00:00:00Z",
  "application_number": "16/117894",
  "art_unit": "3723",
  "assignees": [
    {
      "city": "Needham",
      "country": "US",
      "name": "SharkNinja Operating LLC",
      "state": "MA"
    }
  ],
  "assistant_examiner": null,
  "attorney_names": [
    "Grossman Tucker Perreault & Pfleger, PLLC"
  ],
  "claims_html": null,
  "continuity_data": [
    "us-provisional-application US 62553247 20170901"
  ],
  "cpc_additional": [],
  "cpc_inventive": [
    "A47L9/0072"
  ],
  "database": "USPAT",
  "date_published": "2022-02-01T00:00:00Z",
  "description_html": null,
  "document_id": "US 11234567 B2",
  "family_id": 65514619,
  "foreign_references": [
    "CN 1212143 A 19990300 cited by examiner"
  ],
  "guid": "US-11234567-B2",
  "invention_title": "Vacuum cleaner tool having a rotatable duct for moving between a use position and storage position on a vacuum cleaner",
  "inventors": [
    {
      "city": "Dover",
      "country": "US",
      "name": "Thorne; Jason B.",
      "state": "MA"
    }
  ],
  "ipc_codes": [
    "A47L9/00"
  ],
  "kind_code": "B2",
  "number_of_claims": 19,
  "number_of_drawing_sheets": 14,
  "observed_at_ms": 1797184398863,
  "other_references": [
    "PCT Search Report and Written Opinion dated Nov. 1, 2018, received in corresponding PCT Application No. PCT/US18/48858, 11 pgs. cited by applicant"
  ],
  "page_count": 20,
  "primary_examiner": "Carlson; Marc",
  "publication_number": "11234567",
  "source_url": "https://ppubs.uspto.gov/pubwebapp/external.html?q=11234567.pn.&db=USPAT",
  "us_classification": "1/1",
  "us_references": [
    "US 4776059 A Worwag 19881000 cited by examiner A47L 9/02 15/331"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `publication_number` | The standard publication number of the patent or pre-grant application as a string. |
| `document_id` | The full publication identifier including country code, number, and kind code (for example, 'US 11234567 B2'). |
| `application_filing_date` | The date when the patent application was filed, formatted as an ISO 8601 UTC timestamp. |
| `assignees[].name` | The legal name of the entity or individual to whom patent rights have been assigned. |
| `inventors[].name` | The full name of an inventor listed on the patent document, typically formatted as 'Last; First M.'. |
| `cpc_inventive[]` | Cooperative Patent Classification (CPC) codes representing the inventive aspects of the filing. |
| `claims_html` | The complete HTML markup of the patent claims, returned only when 'include_full_text' is set to true; otherwise null. |
| `us_references[]` | Cited US patent documents, including publication details, citation source (examiner or applicant), and classification codes. |
| `source_url` | The direct web URL to the document record on the USPTO Patent Public Search portal. |

### Notes

- The 'number' parameter accepts standard patent numbers (e.g., 11234567, RE48123, D912345), pre-grant publication numbers (with or without slashes), or internal GUIDs (e.g., US-11234567-B2).
- Setting 'include_full_text' to true populates 'claims_html' and 'description_html', which substantially increases payload size.
- To find relevant patent numbers before calling this endpoint, use [uspto/patent-search](/apis/uspto/patent-search), or check subsequent ownership changes via [uspto/assignments](/apis/uspto/assignments).
- Data comes from USPTO and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/patent-document.json`](../../../catalog/models/uspto/patent-document.json) · Store page: https://www.sandbase.ai/model/uspto/patent-document
