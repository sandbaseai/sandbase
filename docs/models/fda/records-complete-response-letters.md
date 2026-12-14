# FDA Records Complete Response Letters API: pricing, parameters and code examples

`fda/records-complete-response-letters` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find CRLs issued in a time window, to a company, for an application or citing a deficiency such as "Form 483" or immunogenicity.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-complete-response-letters"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-complete-response-letters', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-complete-response-letters", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-complete-response-letters", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-complete-response-letters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Words that must all appear in the letter text; wrap a phrase in double quotes, e.g. "Form 483" or immunogenicity.  |
| `company_name` | string |  | Company name words, e.g. Regeneron.  |
| `letter_date_to` | string |  | Latest letter date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `letter_date_from` | string |  | Earliest letter date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `application_number` | string |  | NDA or BLA number, e.g. NDA218705, BLA 761303 or 761303. Pattern: ^ *([Nn][Dd][Aa]\|[Bb][Ll][Aa]?)? *[0-9]{6} *$.  |
| `application_status` | string |  | approved: FDA has since approved the application; unapproved: it has not.  |

## Details

Search FDA complete response letters (CRLs), the letters FDA sends when it will not approve an NDA or BLA as submitted, as published in openFDA. Filter by letter date range, words in the letter, company, application number and whether the application was later approved; newest first. Each letter has its date, type, company, application numbers, review office and signatory, the letter's own section headings, a short excerpt and the PDF link. FDA posts CRLs in batches, so last_updated is the dataset date and a letter a sponsor has announced may not be published yet.

### When to use

Find CRLs issued in a time window, to a company, for an application or citing a deficiency such as "Form 483" or immunogenicity. Read a letter in full with complete_response_letter; join to drug_applications and drug_application_documents through application_numbers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-complete-response-letters" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_number` | string | No | NDA or BLA number, e.g. NDA218705, BLA 761303 or 761303. Pattern: ^ *([Nn][Dd][Aa]/[Bb][Ll][Aa]?)? *[0-9]{6} *$. |
| `application_status` | string | No | approved: FDA has since approved the application; unapproved: it has not. |
| `company_name` | string | No | Company name words, e.g. Regeneron. |
| `letter_date_from` | string | No | Earliest letter date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `letter_date_to` | string | No | Latest letter date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `limit` | number | No | Limit. |
| `query` | string | No | Words that must all appear in the letter text; wrap a phrase in double quotes, e.g. "Form 483" or immunogenicity. |
| `skip` | number | No | Skip. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-08-13",
  "letters": [
    {
      "application_numbers": [
        "BLA761303"
      ],
      "application_status": "unapproved",
      "company_name": "Regeneron Pharmaceuticals, Inc.",
      "excerpt": "…FACILITY INSPECTIONS (1) Following a CGMP inspection of oe , listed in this application, FDA conveyed deficiencies to the representative of the facility. Th...",
      "fda_center": "CDER",
      "fda_offices": [],
      "letter_date": "2025-07-30",
      "letter_type": "COMPLETE RESPONSE",
      "pdf_url": "https://download.open.fda.gov/crl/CRL_BLA761303_20250730.pdf",
      "section_headings": [
        "FACILITY INSPECTIONS"
      ],
      "signed_by": null,
      "signed_by_title": null,
      "source_url": "https://api.fda.gov/transparency/crl.json?search=%28application_number%3ABLA%5C+761303*+OR+application_number%3ABL%5C+761303*%29+AND+letter_date%3A%5B2025073...",
      "submissions": [],
      "text_available": true
    }
  ],
  "next_skip": null,
  "observed_at_ms": 1793380055038,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://api.fda.gov/transparency/crl.json?search=company_name%3A%22Regeneron%22&sort=letter_date%3Adesc&skip=0&limit=10",
  "total_matching": 5
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-complete-response-letters.json`](../../../catalog/models/fda/records-complete-response-letters.json) · Store page: https://www.sandbase.ai/model/fda/records-complete-response-letters
