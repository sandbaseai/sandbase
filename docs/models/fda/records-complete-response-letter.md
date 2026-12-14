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
  -d '{"model": "fda/records-complete-response-letter", "application_number": "NDA020702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-complete-response-letter', {'application_number': 'NDA020702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-complete-response-letter", {
  "application_number": "NDA020702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-complete-response-letter", sandbase.Params{
	"application_number": "NDA020702",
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

Read one FDA complete response letter in full from openFDA: the fields complete_response_letters returns plus the letter's OCR text and a list of the application's other published CRLs. Without letter_date it returns the application's most recent letter.

### When to use

Read the deficiencies FDA cited and the steps it asked for in a CRL, after complete_response_letters or straight from an NDA or BLA number.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-complete-response-letter" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"application_number": "NDA020702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_number` | string | Yes | NDA or BLA number, e.g. NDA218705, BLA 761303 or 761303. An application with no published CRL is not_found. Pattern: ^ *([Nn][Dd][Aa]/[Bb][Ll][Aa]?)? *[0-9]{6} *$. |
| `letter_date` | string | No | Letter date, YYYY-MM-DD; omit for the most recent letter. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `submission` | string | No | Only needed when an application has two letters on one day, e.g. Original 1 or Original 2 for BLA761303 on 2024-03-22. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "application_numbers": [
    "BLA761303"
  ],
  "application_status": "unapproved",
  "company_name": "Regeneron Pharmaceuticals, Inc.",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "fda_center": null,
  "fda_offices": [],
  "last_updated": "2026-08-13",
  "letter_date": "2024-03-22",
  "letter_type": "COMPLETE RESPONSE",
  "observed_at_ms": 1793380063190,
  "other_letters": [
    {
      "application_status": "unapproved",
      "letter_date": "2025-07-30",
      "letter_type": "COMPLETE RESPONSE",
      "submissions": []
    }
  ],
  "pdf_url": "https://download.open.fda.gov/crl/CRL_BLA761303Original2_20240322.pdf",
  "section_headings": [
    "CLINICAL"
  ],
  "signed_by": null,
  "signed_by_title": null,
  "source_url": "https://api.fda.gov/transparency/crl.json?search=%28application_number%3ABLA%5C+761303*+OR+application_number%3ABL%5C+761303*%29+AND+letter_date%3A%5B2024032...",
  "submissions": [
    "Original 2"
  ],
  "text": "ADMINISTRATION\n\no FN U.S. FOOD & DRUG\n&\n\nBLA 761303/Original 2\nCOMPLETE RESPONSE\n\nRegeneron Pharmaceuticals, Inc.\nAttention: Hsiao-Chi Lo, PhD\nDirector, Regu...",
  "text_available": true
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-complete-response-letter.json`](../../../catalog/models/fda/records-complete-response-letter.json) · Store page: https://www.sandbase.ai/model/fda/records-complete-response-letter
