# FDA Records Complete Response Letter API: pricing, parameters and code examples

`fda/records-complete-response-letter` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read the deficiencies FDA cited and the steps it asked for in a CRL, after complete_response_letters or straight from an NDA or BLA number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-complete-response-letter", "application_number": "BLA125842"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-complete-response-letter', {'application_number': 'BLA125842'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-complete-response-letter", {
  "application_number": "BLA125842"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-complete-response-letter", sandbase.Params{
	"application_number": "BLA125842",
})
```

Same call via the path form: `POST /v1/api/fda/records-complete-response-letter` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `submission` | string |  | Only needed when an application has two letters on one day, e.g. Original 1 or Original 2 for BLA761303 on 2024-03-22.  |
| `letter_date` | string |  | Letter date, YYYY-MM-DD; omit for the most recent letter. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `application_number` | string | yes | NDA or BLA number, e.g. NDA218705, BLA 761303 or 761303. An application with no published CRL is not_found. Pattern: ^ *([Nn][Dd][Aa]\|[Bb][Ll][Aa]?)? *[0-9]{6} *$.  |

## Details

This API retrieves the full details and OCR text of an individual FDA Complete Response Letter (CRL) issued for a drug or biologic application. It requires an NDA or BLA application number, with optional filters for the letter date and submission designation. When no date is provided, the endpoint returns the most recent published letter for that application.

### Use cases

- Extract specific clinical or manufacturing deficiencies cited by the FDA for an unapproved application.
- Track regulatory correspondence history alongside related filings by reviewing other letters listed for an application.
- Download the original scanned correspondence document using the direct PDF URL.
- Analyze parsed document sections and OCR text to determine remediation steps required by the agency.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-complete-response-letter" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"application_number": "BLA125842"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_number` | string | Yes | NDA or BLA number, e.g. NDA218705, BLA 761303 or 761303. An application with no published CRL is not_found. Pattern: ^ *([Nn][Dd][Aa]/[Bb][Ll][Aa]?)? *[0-9]{6} *$. |
| `letter_date` | string | No | Letter date, YYYY-MM-DD; omit for the most recent letter. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `submission` | string | No | Only needed when an application has two letters on one day, e.g. Original 1 or Original 2 for BLA761303 on 2024-03-22. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "application_numbers": [
    "BLA125842"
  ],
  "application_status": "unapproved",
  "company_name": "Capricor, Inc.",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "fda_center": "CBER",
  "fda_offices": [],
  "last_updated": "2026-11-27",
  "letter_date": "2026-11-20",
  "letter_type": "COMPLETE RESPONSE",
  "observed_at_ms": 1797263106798,
  "other_letters": [
    {
      "application_status": "unapproved",
      "letter_date": "2025-07-09",
      "letter_type": "COMPLETE RESPONSE",
      "submissions": []
    }
  ],
  "pdf_url": "https://download.open.fda.gov/crl/CRL_BLA125842_20261120.pdf",
  "section_headings": [
    "BACKGROUND"
  ],
  "signed_by": null,
  "signed_by_title": null,
  "source_url": "https://api.fda.gov/transparency/crl.json?search=%28application_number%3ABLA%5C+125842*+OR+application_number%3ABL%5C+125842*%29+AND+letter_date%3A%5B2026112...",
  "submissions": [],
  "text": "i Lg YN U.S. FOOD & DRUG\n\nADMINISTRATION\n\nOur STN: BL 125842/0 COMPLETE RESPONSE\nNovember 20, 2026\n\nCapricor, Inc.\n\nAttention: Margaret Kayo, PhD, MBA\n10865 ...",
  "text_available": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `application_numbers[]` | List of FDA New Drug Application (NDA) or Biologics License Application (BLA) identifiers associated with the letter. |
| `application_status` | Approval status of the application at the time the letter was tracked, such as 'unapproved'. |
| `company_name` | Name of the drug sponsor or applicant company that received the letter. |
| `letter_date` | Issuance date of the complete response letter in YYYY-MM-DD format. |
| `pdf_url` | Direct URL to download the scanned PDF copy of the letter from openFDA. |
| `section_headings[]` | List of extracted section titles identified in the body of the letter, such as 'CLINICAL DEFICIENCIES'. |
| `text` | Full plain text of the letter extracted via optical character recognition (OCR). |
| `text_available` | Boolean indicator showing whether OCR text was successfully extracted and included. |
| `other_letters[].letter_date` | Issuance date in YYYY-MM-DD format for other published complete response letters under the same application. |

### Notes

- The `application_number` supports NDA and BLA formats with or without prefixes and spaces (for example, 'BLA125842', 'NDA 218705', or '761303'). Applications without published letters return a not found response.
- The `letter_date` parameter accepts YYYY-MM-DD formatting, and `submission` is only needed to disambiguate multiple letters issued on the same day.
- To search and discover letters across multiple applications before retrieving the full text here, query [fda/records-complete-response-letters](/apis/fda/records-complete-response-letters).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-complete-response-letter.json`](../../../catalog/models/fda/records-complete-response-letter.json) · Store page: https://www.sandbase.ai/model/fda/records-complete-response-letter
