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
  -d '{"model": "fda/records-warning-letter", "url": "https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/020702Orig1s081ltr.pdf"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-warning-letter', {'url': 'https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/020702Orig1s081ltr.pdf'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-warning-letter", {
  "url": "https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/020702Orig1s081ltr.pdf"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-warning-letter", sandbase.Params{
	"url": "https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/020702Orig1s081ltr.pdf",
})
```

Same call via the path form: `POST /v1/api/fda/records-warning-letter` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Letter page URL from warning_letters, e.g. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026. A missing page is not_found.…  |

## Details

Read one FDA warning letter, or a posted close-out or response letter, from fda.gov: company, MARCS-CMS case number, letter date, issuing office, delivery method, regulated products, the recipient and office header blocks, and the full letter text as plain paragraphs.

### When to use

Read the violations, cited regulations and requested corrective actions in a letter found with warning_letters, or a pasted fda.gov warning letter URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-warning-letter" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2024/020702Orig1s081ltr.pdf"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Letter page URL from warning_letters, e.g. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026. A missing page is not_found. Pattern: ^https?://(www\.)?fda\.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/[a-z0-9-]+/?([?#].*)?$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1792445854182,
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

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-warning-letter.json`](../../../catalog/models/fda/records-warning-letter.json) · Store page: https://www.sandbase.ai/model/fda/records-warning-letter
