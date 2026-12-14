# Companies House Advanced Search API: pricing, parameters and code examples

`companies-house/advanced-search` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search companies by name, free-text registered-office address, dates, status, type and one SIC code.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/advanced-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/advanced-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/advanced-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/advanced-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/companies-house/advanced-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | One-based, 20 rows per full page; source stops at 10,000 results.  |
| `types` | array |  | Types.  |
| `sic_code` | string |  | Exactly one SIC code. The website does not accept lists. Pattern: ^[0-9]{5}$.  |
| `statuses` | array |  | Statuses.  |
| `subtypes` | array |  | Subtypes.  |
| `dissolved_to` | string |  | YYYY-MM-DD. Dissolution bounds must be 2010 or later.  |
| `name_excludes` | string |  | Name excludes.  |
| `name_includes` | string |  | Name includes.  |
| `dissolved_from` | string |  | YYYY-MM-DD. Dissolution bounds must be 2010 or later.  |
| `incorporated_to` | string |  | YYYY-MM-DD. Dissolution bounds must be 2010 or later.  |
| `incorporated_from` | string |  | YYYY-MM-DD. Dissolution bounds must be 2010 or later.  |
| `registered_office_contains` | string |  | Registered office contains.  |

## Details

Search companies by name, free-text registered-office address, dates, status, type and one SIC code. Returns one page; source limits access to 10,000 results and dissolved coverage to 2010 onward.

### When to use

Search companies by name, free-text registered-office address, dates, status, type and one SIC code. Returns one page; source limits access to 10,000 results and dissolved coverage to 2010 onward.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/advanced-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `dissolved_from` | string | No | YYYY-MM-DD. Dissolution bounds must be 2010 or later. |
| `dissolved_to` | string | No | YYYY-MM-DD. Dissolution bounds must be 2010 or later. |
| `incorporated_from` | string | No | YYYY-MM-DD. Dissolution bounds must be 2010 or later. |
| `incorporated_to` | string | No | YYYY-MM-DD. Dissolution bounds must be 2010 or later. |
| `name_excludes` | string | No | Name excludes. |
| `name_includes` | string | No | Name includes. |
| `page` | number | No | One-based, 20 rows per full page; source stops at 10,000 results. |
| `registered_office_contains` | string | No | Registered office contains. |
| `sic_code` | string | No | Exactly one SIC code. The website does not accept lists. Pattern: ^[0-9]{5}$. |
| `statuses` | array<string> | No | Statuses. |
| `subtypes` | array<string> | No | Subtypes. |
| `types` | array<string> | No | Types. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dissolved_coverage_from": "2010-01-01",
  "observed_at_ms": 1789834000000,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": 2,
    "next_url": "https://find-and-update.company-information.service.gov.uk/advanced-search/get-results?companyNameIncludes=tesco&incorporationFromDay=&incorporationFromMonth...",
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": 10000,
    "total_reported": 102
  },
  "records": [
    {
      "address": null,
      "company_number": "SA000044",
      "company_type": "Assurance company",
      "disqualification_id": null,
      "disqualification_kind": null,
      "dissolved_on": null,
      "incorporated_on": null,
      "kind": "company",
      "matching_previous_names": [],
      "name": "TESCO PERSONAL FINANCE LIFE LIMITED",
      "officer_id": null,
      "sic_codes": [],
      "status": "Active",
      "subtype": null,
      "summary": "TESCO PERSONAL FINANCE LIFE LIMITED Active Assurance company SA000044",
      "url": "https://find-and-update.company-information.service.gov.uk/company/SA000044"
    }
  ],
  "returned": 20,
  "source_url": "https://find-and-update.company-information.service.gov.uk/advanced-search/get-results?companyNameIncludes=tesco&status=active&incorporationFromDay=&incorpor...",
  "state": "found"
}
```

### Notes

- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/advanced-search.json`](../../../catalog/models/companies-house/advanced-search.json) · Store page: https://www.sandbase.ai/model/companies-house/advanced-search
