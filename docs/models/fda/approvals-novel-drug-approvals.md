# FDA Approvals Novel Drug Approvals API: pricing, parameters and code examples

`fda/approvals-novel-drug-approvals` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Launch tracking: which new drugs FDA approved this year or in a past year (2021 on), or when a given new drug was approved.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/approvals-novel-drug-approvals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/approvals-novel-drug-approvals', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/approvals-novel-drug-approvals", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/approvals-novel-drug-approvals", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/approvals-novel-drug-approvals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `year` | number |  | Calendar year, 2021 to the current year; default the current year.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Drug name, active ingredient or approved use words, e.g. suzetrigine or breast cancer.  |

## Details

This API retrieves FDA Center for Drug Evaluation and Research (CDER) novel drug approvals, covering new molecular entities and new therapeutic biologics for a single calendar year. Results are sorted newest approval first and include drug trade names, active ingredients, approval dates, approved indications, and snapshot links. Requests accept an optional year from 2021 to the current year, a text search query, and pagination parameters.

### Use cases

- Monitor newly approved molecular entities and therapeutic biologics during the current calendar year.
- Identify historical approval dates and authorized indications for novel treatments approved since 2021.
- Search for novel therapies approved to treat specific medical conditions, such as primary central nervous system lymphoma.
- Track annual counts and sequences of novel therapeutic approvals by FDA's assigned running numbers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/approvals-novel-drug-approvals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `query` | string | No | Drug name, active ingredient or approved use words, e.g. suzetrigine or breast cancer. |
| `skip` | number | No | Skip. |
| `year` | number | No | Calendar year, 2021 to the current year; default the current year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "approvals": [
    {
      "active_ingredient": "sodium dichloroacetate",
      "application_number": null,
      "approval_date": "2026-12-11",
      "approved_use": "To treat primary pyruvate dehydrogenase complex deficiency (PDCD)",
      "drug_name": "Kindosys",
      "number": 59,
      "trials_snapshot_url": null
    }
  ],
  "content_current_as_of": "2026-12-11",
  "license": {
    "attribution": "Source: U.S. Food and Drug Administration (FDA), Novel Drug Approvals (CDER). Use does not imply FDA endorsement.",
    "name": "Public domain (U.S. Government work)",
    "url": "https://www.fda.gov/about-fda/about-website/website-policies"
  },
  "next_skip": 25,
  "observed_at_ms": 1797196927398,
  "skip": 0,
  "source_url": "https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2026",
  "total_matching": 59,
  "year": 2026
}
```

### Response fields

| Field | Meaning |
|---|---|
| `approvals[].drug_name` | The commercial brand or trade name of the approved novel drug. |
| `approvals[].active_ingredient` | The generic or non-proprietary active ingredient name of the drug. |
| `approvals[].approval_date` | The date the FDA granted novel drug approval, formatted as YYYY-MM-DD. |
| `approvals[].approved_use` | The medical indication or clinical condition authorized by the FDA on the approval date. |
| `approvals[].number` | The sequential running number assigned by the FDA to novel drug approvals within that calendar year. |
| `approvals[].application_number` | The FDA application identifier (NDA or BLA), or null if not linked on the source listing. |
| `approvals[].trials_snapshot_url` | URL linking to the FDA Drug Trials Snapshot page for the drug, or null if unavailable. |
| `total_matching` | The total number of novel drug approvals matching the specified filter criteria for the selected year. |
| `year` | The calendar year for which approvals are reported. |

### Notes

- Data is retrieved for one calendar year per request (defaults to the current year, with coverage starting from 2021).
- Pagination uses `limit` and `skip`, with `next_skip` providing the offset for the next page of results.
- For general application lifecycle events including supplements, refer to [fda/records-drug-applications](/apis/fda/records-drug-applications), or check [fda/approvals-first-generics](/apis/fda/approvals-first-generics) for initial generic drug authorizations.
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/approvals-novel-drug-approvals.json`](../../../catalog/models/fda/approvals-novel-drug-approvals.json) · Store page: https://www.sandbase.ai/model/fda/approvals-novel-drug-approvals
