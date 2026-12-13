# USPTO Assignments API: pricing, parameters and code examples

`uspto/assignments` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You need who owns or has a security interest in a patent or trademark, or the reel/frame of a recorded assignment.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/assignments", "kind": "patent", "property": "11234567", "search_by": "patentNumber"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/assignments', {'kind': 'patent', 'property': '11234567', 'search_by': 'patentNumber'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/assignments", {
  "kind": "patent",
  "property": "11234567",
  "search_by": "patentNumber"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/assignments", sandbase.Params{
	"kind": "patent",
	"property": "11234567",
	"search_by": "patentNumber",
})
```

Same call via the path form: `POST /v1/api/uspto/assignments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string | yes | Kind.  |
| `page` | number |  | Page.  |
| `property` | string | yes | The identifier value, e.g. 11234567.  |
| `search_by` | string | yes | Identifier type. patent: patentNumber, applicationNumber (digits, no slash), publicationNumber (US20190069740A1; bare digits get US and A1 added). trademark: serialNumber, registrationNumber.  |
| `rows_per_page` | number |  | Rows per page.  |

## Details

Recorded ownership transfers from the USPTO Assignment Center for one patent property (by patent, application or publication number) or one trademark property (by serial or registration number): each recorded assignment with reel/frame, conveyance type, execution and recordation dates, assignors, assignees and correspondent, plus the property's bibliographic summary.

### When to use

You need who owns or has a security interest in a patent or trademark, or the reel/frame of a recorded assignment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/assignments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kind": "patent", "property": "11234567", "search_by": "patentNumber"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kind` | string | Yes | Kind. |
| `page` | number | No | Page. |
| `property` | string | Yes | The identifier value, e.g. 11234567. |
| `rows_per_page` | number | No | Rows per page. |
| `search_by` | string | Yes | Identifier type. patent: patentNumber, applicationNumber (digits, no slash), publicationNumber (US20190069740A1; bare digits get US and A1 added). trademark: serialNumber, registrationNumber. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "assignments": [
    {
      "assignees": [
        {
          "address_lines": [
            "89 A STREET"
          ],
          "city": "NEEDHAM",
          "country": "UNITED STATES",
          "name": "SHARKNINJA OPERATING LLC",
          "postal_code": "02494",
          "state": "MASSACHUSETTS"
        }
      ],
      "assignors": [
        {
          "execution_date": "11/26/2018",
          "name": "THORNE, JASON B."
        }
      ],
      "conveyance": "ASSIGNMENT OF ASSIGNOR'S INTEREST",
      "conveyance_code": 23,
      "correspondent": {
        "address_lines": [
          "55 SOUTH COMMERCIAL STREET"
        ],
        "name": "KEVIN J. CARROLL"
      },
      "execution_date": "11/28/2018",
      "frame_number": 718,
      "image_url": "https://assignmentcenter.uspto.gov/ipas/search/api/v3/public/download/patent/47902/718",
      "mail_date": "01/07/2019",
      "page_count": 7,
      "recordation_date": "01/04/2019",
      "reel_frame": "47902/0718",
      "reel_number": 47902
    }
  ],
  "kind": "patent",
  "next_page": null,
  "observed_at_ms": 1797128329525,
  "page": 1,
  "property": "11234567",
  "property_summary": {
    "applicationNumber": "16117894",
    "fillingDate": "08/30/2018",
    "internationalPublicationDate": null,
    "internationalRegistrationNumber": null,
    "inventionTitle": "VACUUM CLEANER TOOL HAVING A ROTATABLE DUCT FOR MOVING BETWEEN A USE POSITION AND STORAGE POSITION ON A VACUUM CLEANER",
    "inventors": "THORNE, Jason B.; CALVINO, Alexander; SU, Mingshun; YANG, Robert; CAI, Charlie; HOWES, Gordon; BOND, Brian M.; CORNELIUS, Leanna",
    "issueDate": "02/01/2022",
    "patentNumber": "11234567",
    "pctNumber": null,
    "pctNumber17": null,
    "propertySequenceNumber": 0,
    "publicIndicator": "Y",
    "publicationDate": "03/07/2019",
    "publicationNumber": "US20190069740A1"
  },
  "search_by": "patentNumber",
  "source_url": "https://assignmentcenter.uspto.gov/search/patent",
  "total_rows": 2
}
```

### Notes

- Data comes from USPTO through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/assignments.json`](../../../catalog/models/uspto/assignments.json) · Store page: https://www.sandbase.ai/model/uspto/assignments
