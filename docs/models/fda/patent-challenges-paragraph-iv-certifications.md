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

This API retrieves records from the FDA's Paragraph IV patent certifications list for small-molecule drug products. It tracks generic drug challenges against reference listed drugs, including submission dates, generic counts, 180-day exclusivity determinations, and patent expiration dates. Users can filter results by application number, drug name, exclusivity status, and date ranges for submissions or patent expirations.

### Use cases

- Track whether generic manufacturers have filed patent challenges against a specific brand-name drug.
- Monitor the 180-day market exclusivity status and eligibility decisions for first-filing generic applicants.
- Identify when the last qualifying patent expires for products undergoing Paragraph IV challenges.
- Forecast generic market entry timelines by evaluating first applicant approval dates and submission volumes.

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

### Response fields

| Field | Meaning |
|---|---|
| `certifications[].reference_listed_drug` | The brand name of the reference listed drug whose patents are challenged. |
| `certifications[].rld_application_number` | The FDA New Drug Application (NDA) number for the reference listed drug. |
| `certifications[].strength` | The specific dosage strength of the drug product, such as 42 mg. |
| `certifications[].anda_count` | The number of substantially complete Abbreviated New Drug Applications submitted with a Paragraph IV certification. |
| `certifications[].submission_date` | The date the FDA received the first substantially complete Paragraph IV certification, formatted as YYYY-MM-DD. |
| `certifications[].exclusivity_status` | An array of FDA determinations regarding 180-day generic exclusivity, such as eligible, extinguished, or deferred. |
| `certifications[].last_qualifying_patent_expirations[]` | The expiration date of the last qualifying patent associated with the challenge, in YYYY-MM-DD format. |
| `total_matching` | The total count of certification records matching the specified query filters. |
| `next_skip` | The offset value to pass into the skip parameter to retrieve the next page of results. |

### Notes

- Pagination is managed using the `limit` and `skip` parameters, with `next_skip` indicating the offset for subsequent pages.
- All date filter parameters (`submitted_from`, `submitted_to`, `patent_expires_from`, `patent_expires_to`) require the `YYYY-MM-DD` format.
- To review comprehensive patent listings or approved generic market entries, consult the [fda/records-orange-book](/apis/fda/records-orange-book) and [fda/approvals-first-generics](/apis/fda/approvals-first-generics) endpoints.
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/patent-challenges-paragraph-iv-certifications.json`](../../../catalog/models/fda/patent-challenges-paragraph-iv-certifications.json) · Store page: https://www.sandbase.ai/model/fda/patent-challenges-paragraph-iv-certifications
