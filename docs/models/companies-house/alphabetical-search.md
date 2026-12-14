# Companies House Alphabetical Search API: pricing, parameters and code examples

`companies-house/alphabetical-search` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read an alphabetical window of company names with opaque previous/next cursors.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/alphabetical-search", "company_name": "TESCO"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/alphabetical-search', {'company_name': 'TESCO'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/alphabetical-search", {
  "company_name": "TESCO"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/alphabetical-search", sandbase.Params{
	"company_name": "TESCO",
})
```

Same call via the path form: `POST /v1/api/companies-house/alphabetical-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_name` | string | yes | Company name.  |
| `search_after` | string |  | Search after.  |
| `search_before` | string |  | Search before.  |

## Details

This API retrieves an alphabetical window of registered company names centered around a specified target string. It returns matching records alongside cursor tokens that allow sequential navigation backward and forward through the register. The request accepts a target company name and optional cursor strings for pagination.

### Use cases

- Browsing neighboring company names in the register around a specific prefix.
- Checking for potential naming conflicts or visually identical corporate entity names.
- Sequentially traversing the company registry in strict alphabetical order.
- Auditing company records that share similar leading alphabetic characters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/alphabetical-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_name": "TESCO"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_name` | string | Yes | Company name. |
| `search_after` | string | No | Search after. |
| `search_before` | string | No | Search before. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "match_mode": "alphabetical_window",
  "observed_at_ms": 1797128927746,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": "TESCOBARBERSWOOD:07137692",
    "next_page": null,
    "next_url": "https://find-and-update.company-information.service.gov.uk/alphabetical-search/get-results?companyName=TESCO&searchAfter=TESCOBARBERSWOOD%3A07137692",
    "page": null,
    "previous_cursor": "TESCFINANCE:14963284",
    "previous_page": null,
    "previous_url": "https://find-and-update.company-information.service.gov.uk/alphabetical-search/get-results?companyName=TESCO&searchBefore=TESCFINANCE%3A14963284",
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [
    {
      "address": null,
      "company_number": "14963284",
      "company_type": null,
      "disqualification_id": null,
      "disqualification_kind": null,
      "dissolved_on": null,
      "incorporated_on": null,
      "kind": "company",
      "matching_previous_names": [],
      "name": "TESC FINANCE LTD",
      "officer_id": null,
      "sic_codes": [],
      "status": "Dissolved",
      "subtype": null,
      "summary": "TESC FINANCE LTD 14963284 Dissolved",
      "url": "https://find-and-update.company-information.service.gov.uk/company/14963284"
    }
  ],
  "returned": 40,
  "source_url": "https://find-and-update.company-information.service.gov.uk/alphabetical-search/get-results?companyName=TESCO",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `match_mode` | The search mode used for the query, such as 'alphabetical_window'. |
| `pagination.next_cursor` | The opaque token used in search_after to fetch the next alphabetical slice. |
| `pagination.previous_cursor` | The opaque token used in search_before to fetch the preceding alphabetical slice. |
| `records[].company_number` | The official registration number assigned to the company by Companies House. |
| `records[].name` | The registered legal name of the entity. |
| `records[].status` | The current operational status of the company, such as 'Dissolved' or 'Active'. |
| `records[].url` | The Companies House web URL for the specific company profile. |
| `returned` | The total number of company records returned in the current response window. |

### Notes

- This endpoint performs an alphabetical index lookup rather than a substring or full-text query; for keyword queries, use [Companies House Search](/apis/companies-house/search).
- Pagination uses opaque tokens via search_before and search_after, rather than integer page numbers.
- For detailed company profiles or filings, look up the extracted company_number using [Companies House Company](/apis/companies-house/company).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/alphabetical-search.json`](../../../catalog/models/companies-house/alphabetical-search.json) · Store page: https://www.sandbase.ai/model/companies-house/alphabetical-search
