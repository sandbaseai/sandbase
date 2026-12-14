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

This API performs advanced searches on UK companies registered with Companies House using specific criteria such as name patterns, registered address text, incorporation or dissolution date ranges, statuses, types, and SIC codes. It returns paginated company summaries containing identifiers, company types, registration statuses, and relevant filing dates. Dissolution search coverage starts from 2010 onward, and overall query results are capped at 10,000 records.

### Use cases

- Find active businesses within a specific industry by providing a single 5-digit SIC code.
- Identify companies incorporated or dissolved within a specific calendar range.
- Locate companies sharing a specific registered office address string or postal area.
- Filter prospective business entities by inclusion and exclusion terms in their registered names.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/advanced-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name_includes": "TESCO"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dissolved_coverage_from": "2010-01-01",
  "observed_at_ms": 1797262182918,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": 2,
    "next_url": "https://find-and-update.company-information.service.gov.uk/advanced-search/get-results?companyNameIncludes=TESCO&incorporationFromDay=&incorporationFromMonth...",
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": 10000,
    "total_reported": 255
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
  "source_url": "https://find-and-update.company-information.service.gov.uk/advanced-search/get-results?companyNameIncludes=TESCO&incorporationFromDay=&incorporationFromMonth...",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `pagination.page` | Current 1-based page number of the search results. |
| `pagination.total_reported` | Total number of matching company records reported by the registry for the given query. |
| `pagination.source_result_limit` | Maximum upper bound of reachable search results enforced by the registry (10,000). |
| `records[].company_number` | Official registration identifier assigned to the company by Companies House. |
| `records[].name` | Full registered legal name of the company. |
| `records[].company_type` | Legal structure classification of the entity, such as Private limited company or Assurance company. |
| `records[].status` | Operational state of the company, such as Active, Open, or Dissolved. |
| `records[].address` | Full registered office address text on file, or null if unlisted. |
| `records[].sic_codes[]` | Standard Industrial Classification codes associated with the business activities. |
| `records[].dissolved_on` | Dissolution date of the entity formatted as DD Month YYYY, or null if still active. |

### Notes

- Date parameters ('dissolved_from', 'dissolved_to', 'incorporated_from', 'incorporated_to') require 'YYYY-MM-DD' format, with dissolution searches limited to 2010 or later.
- Each page yields up to 20 records, and queries cannot paginate beyond the 10,000-result threshold.
- Only a single 5-digit SIC code string ('^[0-9]{5}$') is accepted at a time; comma-separated lists or multiple SIC inputs are rejected.
- For detailed company profiles using the returned 'company_number', query [companies-house/company](/apis/companies-house/company).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/advanced-search.json`](../../../catalog/models/companies-house/advanced-search.json) · Store page: https://www.sandbase.ai/model/companies-house/advanced-search
