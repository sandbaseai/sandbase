# FDA Approvals First Generics API: pricing, parameters and code examples

`fda/approvals-first-generics` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Loss of exclusivity in practice: when the first generic of a brand was approved and by whom.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/approvals-first-generics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/approvals-first-generics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/approvals-first-generics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/approvals-first-generics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/approvals-first-generics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `year` | number |  | Calendar year, 2016 to the current year; default the current year.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Generic, brand or indication words, e.g. sitagliptin or Januvia.  |
| `applicant` | string |  | ANDA applicant words, e.g. Teva.  |

## Details

This API returns the FDA Center for Drug Evaluation and Research (CDER) list of first generic drug approvals for a given calendar year from 2016 onward. It provides details including the Abbreviated New Drug Application (ANDA) number, applicant name, generic and brand product names, approval date, and therapeutic indication. Requests query a single year at a time and support filtering by applicant or keyword matching.

### Use cases

- Identify when a brand-name drug first lost market exclusivity to a generic competitor.
- Track which pharmaceutical manufacturers are securing the earliest generic market entrants.
- Monitor annual CDER generic approval milestones for competitive intelligence and pipeline analysis.
- Correlate reference brand NDA numbers with newly approved generic ANDA filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/approvals-first-generics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `applicant` | string | No | ANDA applicant words, e.g. Teva. |
| `limit` | number | No | Limit. |
| `query` | string | No | Generic, brand or indication words, e.g. sitagliptin or Januvia. |
| `skip` | number | No | Skip. |
| `year` | number | No | Calendar year, 2016 to the current year; default the current year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "approvals": [
    {
      "anda_number": "211255",
      "applicant": "Actavis Laboratories FL, Inc.",
      "approval_date": "2026-09-24",
      "brand_application_number": "202811",
      "brand_name": "Linzess Capsule",
      "generic_name": "Linaclotide Capsule",
      "indication": "For the treatment of: irritable bowel syndrome with constipation (IBS-C) in adults and pediatric patients 7 years of age and older, chronic idiopathic consti...",
      "number": 91
    }
  ],
  "content_current_as_of": "2026-11-20",
  "license": {
    "attribution": "Source: U.S. Food and Drug Administration (FDA), First Generic Drug Approvals (CDER). Use does not imply FDA endorsement.",
    "name": "Public domain (U.S. Government work)",
    "url": "https://www.fda.gov/about-fda/about-website/website-policies"
  },
  "next_skip": 25,
  "observed_at_ms": 1797196927255,
  "skip": 0,
  "source_url": "https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/first-generic-drug-approvals",
  "total_matching": 91,
  "year": 2026
}
```

### Response fields

| Field | Meaning |
|---|---|
| `approvals[].anda_number` | The Abbreviated New Drug Application identifier assigned by the FDA as a numeric string. |
| `approvals[].applicant` | The pharmaceutical company or sponsor holding the generic drug approval. |
| `approvals[].approval_date` | The date the FDA granted approval for the generic drug, formatted as YYYY-MM-DD. |
| `approvals[].brand_application_number` | The reference listed drug's FDA application number, when available. |
| `approvals[].brand_name` | The commercial brand name and dosage form of the reference listed product. |
| `approvals[].generic_name` | The active ingredient generic name and dosage form of the approved product. |
| `approvals[].indication` | The approved medical condition or therapeutic use for the generic drug. |
| `total_matching` | The total number of first generic drug approvals matching the query for the specified year. |
| `year` | The calendar year of approvals returned, from 2016 to the current year. |

### Notes

- Queries accept one calendar year at a time between 2016 and the current year, defaulting to the current year when omitted.
- Pagination uses `skip` and `limit`, with the response returning `next_skip` when additional records exist.
- To track patent litigation preceding generic entry, check [fda/patent-challenges-paragraph-iv-certifications](/apis/fda/patent-challenges-paragraph-iv-certifications), or see [fda/records-drug-applications](/apis/fda/records-drug-applications) for comprehensive ANDA filings.
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/approvals-first-generics.json`](../../../catalog/models/fda/approvals-first-generics.json) · Store page: https://www.sandbase.ai/model/fda/approvals-first-generics
