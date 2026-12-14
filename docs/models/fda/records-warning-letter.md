# FDA Records Warning Letter API: pricing, parameters and code examples

`fda/records-warning-letter` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read the violations, cited regulations and requested corrective actions in a letter found with warning_letters, or a pasted fda.gov warning letter URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-warning-letter", "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-warning-letter', {'url': 'https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-warning-letter", {
  "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-warning-letter", sandbase.Params{
	"url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026",
})
```

Same call via the path form: `POST /v1/api/fda/records-warning-letter` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Letter page URL from warning_letters, e.g. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026. A missing page is not_found.…  |

## Details

The FDA Records Warning Letter API retrieves the structured metadata and complete text of an individual FDA warning letter, close-out letter, or response letter published on fda.gov. It requires the letter's fda.gov page URL and returns fields such as the company name, MARCS-CMS case number, issuing office, recipient headers, and plain-text letter body.

### Use cases

- Extract cited regulatory violations and required remediation actions from a specific warning letter.
- Retrieve recipient names, job titles, and physical addresses involved in an enforcement notice.
- Review the full body text of letters identified during search queries in compliance workflows.
- Verify whether a posted warning letter includes related close-out or response documentation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-warning-letter" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Letter page URL from warning_letters, e.g. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026. A missing page is not_found. Pattern: ^https?://(www\.)?fda\.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/[a-z0-9-]+/?([?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "SCA Pharmaceuticals, LLC",
  "content_current_as_of": "2026-10-13",
  "delivery_method": "VIA ELECTRONIC MAIL READ/DELIVERY RECEIPT REQUESTED",
  "issuing_office": "Center for Drug Evaluation and Research (CDER)",
  "letter_date": "2026-09-14",
  "letter_id": "sca-pharmaceuticals-llc-724202-09142026",
  "letter_type": "WARNING LETTER",
  "marcs_cms_number": "724202",
  "observed_at_ms": 1797263111449,
  "parties": [
    {
      "address": "8821 Knoedl Court, Little Rock, AR, 72205-4600, United States",
      "lines": [
        "Kenneth P. Bonnell"
      ],
      "role": "Recipient"
    }
  ],
  "products": [
    "Drugs"
  ],
  "reference_number": null,
  "text": "WARNING LETTER\nWL # 724202\n\nSeptember 14, 2026\n\nDear Mr. Bonnell:\n\nYou registered your facility with the U.S. Food and Drug Administration (FDA) as an outsou...",
  "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_name` | Name of the company or entity cited in the warning letter. |
| `letter_date` | Date the letter was issued, formatted as YYYY-MM-DD. |
| `letter_type` | Classification of the document, such as "WARNING LETTER". |
| `marcs_cms_number` | Unique FDA MARCS-CMS tracking number for the enforcement case. |
| `issuing_office` | FDA center or branch responsible for issuing the notice. |
| `parties[].role` | Role of the entity in the letter, such as "Recipient" or "Issuing Office". |
| `parties[].lines[]` | Recipient or office header lines containing individual names, job titles, or division names. |
| `products[]` | Regulated product types referenced in the letter, such as "Drugs". |
| `text` | Complete letter body and content preserved as plain paragraphs separated by newlines. |

### Notes

- The url parameter must point to a valid warning letter path under fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/.
- If the provided URL does not resolve to an active letter page, the API returns a not_found error.
- To find letter URLs by company name, issue date, or product type, query [fda/records-warning-letters](/apis/fda/records-warning-letters).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-warning-letter.json`](../../../catalog/models/fda/records-warning-letter.json) · Store page: https://www.sandbase.ai/model/fda/records-warning-letter
