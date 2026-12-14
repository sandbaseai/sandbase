# FDA Patent Challenges Paragraph Iv Certifications API: pricing, parameters and code examples

`fda/patent-challenges-paragraph-iv-certifications` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Small-molecule loss of exclusivity: whether generic makers have challenged a brand's patents and when, whether 180-day exclusivity is still possible, and when the last qualifying patent expires.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/patent-challenges-paragraph-iv-certifications"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/patent-challenges-paragraph-iv-certifications', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/patent-challenges-paragraph-iv-certifications", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/patent-challenges-paragraph-iv-certifications", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/patent-challenges-paragraph-iv-certifications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `drug` | string |  | Active ingredient or brand name words, e.g. abemaciclib or Verzenio.  |
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `submitted_to` | string |  | Latest Paragraph IV submission date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `submitted_from` | string |  | Earliest Paragraph IV submission date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `patent_expires_to` | string |  | Latest last-qualifying-patent expiration, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `application_number` | string |  | The RLD's NDA number, e.g. 208716 or NDA 208716.  |
| `exclusivity_status` | string |  | 180-day exclusivity status FDA decided.  |
| `patent_expires_from` | string |  | Earliest last-qualifying-patent expiration, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Search FDA's Paragraph IV patent certifications list: per reference listed drug and strength, the date FDA received the first substantially complete ANDA with a Paragraph IV certification, how many ANDAs, 180-day exclusivity status (eligible, extinguished, deferred, non_forfeiture), decision posting, first applicant approval and first commercial marketing dates, and when the last qualifying patent expires. Read from the current workbook FDA links from its patent certifications page; newest submission first.

### When to use

Small-molecule loss of exclusivity: whether generic makers have challenged a brand's patents and when, whether 180-day exclusivity is still possible, and when the last qualifying patent expires. Use orange_book for an NDA's full patent and exclusivity listing, first_generics for first generics FDA approved, and purple_book for biologics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/patent-challenges-paragraph-iv-certifications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `application_number` | string | No | The RLD's NDA number, e.g. 208716 or NDA 208716. |
| `drug` | string | No | Active ingredient or brand name words, e.g. abemaciclib or Verzenio. |
| `exclusivity_status` | string | No | 180-day exclusivity status FDA decided. |
| `limit` | number | No | Limit. |
| `patent_expires_from` | string | No | Earliest last-qualifying-patent expiration, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `patent_expires_to` | string | No | Latest last-qualifying-patent expiration, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `skip` | number | No | Skip. |
| `submitted_from` | string | No | Earliest Paragraph IV submission date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `submitted_to` | string | No | Latest Paragraph IV submission date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "certifications": [
    {
      "anda_count": 1,
      "decision_posting_dates": [],
      "dosage_form": "Extended-release Tablets",
      "drug_name": "Deutetrabenazine New",
      "exclusivity_status": [],
      "first_applicant_approval_dates": [],
      "first_commercial_marketing_dates": [],
      "last_qualifying_patent_expirations": [
        "2041-06-10"
      ],
      "notes": [],
      "reference_listed_drug": "Austedo XR",
      "rld_application_number": "216354",
      "strength": "42 mg",
      "submission_date": "2026-10-14",
      "submission_note": null
    }
  ],
  "file_url": "https://www.fda.gov/media/194880/download?attachment",
  "license": {
    "attribution": "Source: U.S. Food and Drug Administration (FDA), Paragraph IV Patent Certifications list. Use does not imply FDA endorsement.",
    "name": "Public domain (U.S. Government work)",
    "url": "https://www.fda.gov/about-fda/about-website/website-policies"
  },
  "list_date": "2026-11-23",
  "next_skip": 25,
  "observed_at_ms": 1797196929010,
  "skip": 0,
  "source_url": "https://www.fda.gov/drugs/abbreviated-new-drug-application-anda/patent-certifications-and-suitability-petitions",
  "total_matching": 1658
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/patent-challenges-paragraph-iv-certifications.json`](../../../catalog/models/fda/patent-challenges-paragraph-iv-certifications.json) · Store page: https://www.sandbase.ai/model/fda/patent-challenges-paragraph-iv-certifications
