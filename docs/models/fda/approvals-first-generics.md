# FDA Approvals First Generics API: pricing, parameters and code examples

`fda/approvals-first-generics` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Loss of exclusivity in practice: when the first generic of a brand was approved and by whom.

## Pricing

- **$0.01 per call** (USD)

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

List CDER's first generic drug approvals for one calendar year (2016 on), from FDA's First Generic Drug Approvals page for that year: ANDA number, generic name, ANDA applicant, brand (reference) product with its application number where FDA links it, approval date and indication. Newest approval first.

### When to use

Loss of exclusivity in practice: when the first generic of a brand was approved and by whom. One year per call, default the current year. Use paragraph_iv_certifications for patent challenges still pending, drug_applications for every ANDA, and novel_drug_approvals for new drugs.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "approvals": [
    {
      "anda_number": "202327",
      "applicant": "Watson Laboratories Inc.",
      "approval_date": "2025-12-30",
      "brand_application_number": "021995",
      "brand_name": "Januvia Tablet",
      "generic_name": "Sitagliptin Phosphate Tablet",
      "indication": "Indicated as an adjunct to diet and exercise to improve glycemic control in adults with type 2 diabetes mellitus.",
      "number": 91
    }
  ],
  "content_current_as_of": "2026-05-22",
  "license": {
    "attribution": "Source: U.S. Food and Drug Administration (FDA), First Generic Drug Approvals (CDER). Use does not imply FDA endorsement.",
    "name": "Public domain (U.S. Government work)",
    "url": "https://www.fda.gov/about-fda/about-website/website-policies"
  },
  "next_skip": null,
  "observed_at_ms": 1793392117564,
  "skip": 0,
  "source_url": "https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2025-first-generic-drug-approvals",
  "total_matching": 1,
  "year": 2025
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/approvals-first-generics.json`](../../../catalog/models/fda/approvals-first-generics.json) · Store page: https://www.sandbase.ai/model/fda/approvals-first-generics
