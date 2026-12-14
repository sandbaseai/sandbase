# USPTO Trademark Status API: pricing, parameters and code examples

`uspto/trademark-status` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a serial or registration number and need the current status and parties of the mark.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/trademark-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/trademark-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/trademark-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/trademark-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/uspto/trademark-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `serial_number` | string |  | 8-digit application serial number, e.g. 99363167. Exactly one of serial_number or registration_number. Pattern: ^[0-9]{8}$.  |
| `registration_number` | string |  | US registration number, e.g. 8203243. Pattern: ^[0-9]{6,8}$.  |

## Details

This API retrieves official USPTO Trademark Status and Document Retrieval (TSDR) data for a single trademark record. It returns the current legal status, registered mark text, owner details, goods and services classifications, and prosecution timeline. Requests require exactly one identifier: either an 8-digit application serial number or a 6-to-8-digit registration number.

### Use cases

- Verify whether a trademark application is currently active or abandoned.
- Inspect the owner entity name, legal structure, and jurisdiction for due diligence.
- Track prosecution history events to check if examining office actions or receipts have been issued.
- Retrieve the International Classes and goods and services descriptions registered under a mark.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/trademark-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"serial_number": "50181686"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `registration_number` | string | No | US registration number, e.g. 8203243. Pattern: ^[0-9]{6,8}$. |
| `serial_number` | string | No | 8-digit application serial number, e.g. 99363167. Exactly one of serial_number or registration_number. Pattern: ^[0-9]{8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abandon_date": null,
  "attorney_name": "CAMERON H CALL",
  "cancel_date": null,
  "disclaimer": null,
  "filing_date": "2026-10-26",
  "goods_and_services": [
    {
      "description": "Arranging and conducting youth sports programs; Arranging and conducting youth sports programs in the field of soccer; Arranging and conducting youth sports ...",
      "first_use_date": "2025-06-18",
      "first_use_in_commerce_date": "2025-08-09",
      "international_classes": [
        "041"
      ],
      "status": "ACTIVE",
      "us_classes": [
        "100"
      ]
    }
  ],
  "law_office": null,
  "live": true,
  "mark": "GALAXY SPORTS",
  "mark_description": null,
  "mark_drawing_code": "4",
  "mark_drawing_description": "STANDARD CHARACTER MARK",
  "mark_image_url": "https://tmcms-docs.uspto.gov/cases/50181686/mark/large.png",
  "observed_at_ms": 1797239437897,
  "owners": [
    {
      "citizenship": "FLORIDA",
      "city": "Delray Beach",
      "country": "US",
      "entity_type": "LIMITED LIABILITY COMPANY",
      "name": "Galaxy Sports FLA, LLC",
      "party_type": "ORIGINAL APPLICANT",
      "state": "FL"
    }
  ],
  "prosecution_history": [
    {
      "code": "NWOS",
      "date": "2026-10-26",
      "description": "NEW APPLICATION OFFICE SUPPLIED DATA ENTERED"
    }
  ],
  "pseudo_mark": null,
  "publication_date": null,
  "registration_date": null,
  "registration_number": null,
  "serial_number": "50181686",
  "source_url": "https://tsdr.uspto.gov/#caseNumber=50181686&caseType=SERIAL_NO&searchType=statusSearch",
  "standard_character": true,
  "status_code": 630,
  "status_date": "2026-10-26",
  "status_description": "New application awaiting assignment to an examining attorney. <a href=\"https://www.uspto.gov/dashboard/trademarks/application-timeline.html\">See current trad...",
  "supplemental_register": false,
  "tm5_status": "LIVE/APPLICATION/Awaiting Examination"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `mark` | The literal text string of the word mark or standard character mark. |
| `live` | A boolean indicating whether the mark application or registration is currently active. |
| `status_code` | The internal USPTO numeric status code representing the current state of the application. |
| `status_description` | A descriptive text summary of the current application status, often containing HTML link references. |
| `filing_date` | The initial application filing date formatted as an ISO 8601 string (YYYY-MM-DD). |
| `goods_and_services[].international_classes[]` | Three-digit numeric strings representing the Nice International Classification codes for the goods or services. |
| `owners[].name` | The full legal name of the entity or individual holding the trademark. |
| `prosecution_history[].code` | The four-letter USPTO procedural action code designating the docketed event. |

### Notes

- Requests must include exactly one parameter: either an 8-digit `serial_number` or a 6-to-8-digit `registration_number`.
- Dates throughout the response use the `YYYY-MM-DD` format, while `observed_at_ms` provides the retrieval timestamp in Unix milliseconds.
- If you need to discover serial or registration numbers by company name or mark text first, query [uspto/trademark-search](/apis/uspto/trademark-search).
- To review recorded ownership transfers and security interests, use [uspto/assignments](/apis/uspto/assignments).
- Data comes from USPTO and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/trademark-status.json`](../../../catalog/models/uspto/trademark-status.json) · Store page: https://www.sandbase.ai/model/uspto/trademark-status
