# FDA Records Complete Response Letters API: pricing, parameters and code examples

`fda/records-complete-response-letters` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find CRLs issued in a time window, to a company, for an application or citing a deficiency such as "Form 483" or immunogenicity.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API searches FDA complete response letters (CRLs) issued when a New Drug Application (NDA) or Biologics License Application (BLA) cannot be approved as submitted. Responses provide metadata including letter dates, sponsor company names, application numbers, section headings, text excerpts, and direct links to the official PDFs. Queries can be filtered by application number, company name, date ranges, subsequent approval status, or full-text keywords.

### Use cases

- Identify complete response letters issued to a specific drug sponsor or application number.
- Monitor regulatory rejection trends and recurring issues across specific calendar date ranges.
- Search for specific deficiencies cited by the FDA, such as manufacturing observations or immunogenicity concerns.
- Verify whether an application that previously received a complete response letter was eventually approved.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-11-27",
  "letters": [
    {
      "application_numbers": [
        "BLA125842"
      ],
      "application_status": "unapproved",
      "company_name": "Capricor, Inc.",
      "excerpt": "…BACKGROUND We recognize that Duchenne muscular dystrophy (DMD) is a rare, progressive, and life- imiting, X-linked neuromuscular disease with a profound imp...",
      "fda_center": "CBER",
      "fda_offices": [],
      "letter_date": "2026-11-20",
      "letter_type": "COMPLETE RESPONSE",
      "pdf_url": "https://download.open.fda.gov/crl/CRL_BLA125842_20261120.pdf",
      "section_headings": [
        "BACKGROUND"
      ],
      "signed_by": null,
      "signed_by_title": null,
      "source_url": "https://api.fda.gov/transparency/crl.json?search=%28application_number%3ABLA%5C+125842*+OR+application_number%3ABL%5C+125842*%29+AND+letter_date%3A%5B2026112...",
      "submissions": [],
      "text_available": true
    }
  ],
  "next_skip": 10,
  "observed_at_ms": 1797196915780,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://api.fda.gov/transparency/crl.json?sort=letter_date%3Adesc&skip=0&limit=10",
  "total_matching": 467
}
```

### Response fields

| Field | Meaning |
|---|---|
| `last_updated` | Date the underlying dataset was last updated by the FDA, formatted as YYYY-MM-DD. |
| `total_matching` | Total count of complete response letters matching the query parameters. |
| `letters[].application_numbers[]` | NDA or BLA application identifiers associated with the letter. |
| `letters[].application_status` | Current application status indicating whether the FDA has since approved the application ('approved' or 'unapproved'). |
| `letters[].company_name` | Name of the drug sponsor or company that received the letter. |
| `letters[].fda_center` | FDA center issuing the response, such as CDER or CBER. |
| `letters[].letter_date` | Date the letter was issued, formatted as YYYY-MM-DD. |
| `letters[].section_headings[]` | Section headings extracted directly from the body of the letter. |
| `letters[].excerpt` | Short text snippet extracted from the letter content. |
| `letters[].pdf_url` | Direct URL to download the full complete response letter as a PDF document. |

### Notes

- Application numbers can be submitted with or without prefixes, such as 'NDA218705', 'BLA 761303', or '761303'.
- Date filters ('letter_date_from' and 'letter_date_to') require 'YYYY-MM-DD' format.
- Results support offset pagination via 'skip' and 'limit' parameters, with the next page offset provided in 'next_skip'.
- Application numbers can be cross-referenced with [fda/records-drug-applications](/apis/fda/records-drug-applications) and [fda/records-drug-application-documents](/apis/fda/records-drug-application-documents) for broader submission histories.
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-complete-response-letters.json`](../../../catalog/models/fda/records-complete-response-letters.json) · Store page: https://www.sandbase.ai/model/fda/records-complete-response-letters
