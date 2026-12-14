# Companies House Search API: pricing, parameters and code examples

`companies-house/search` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search one page of public company, officer or disqualification results.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/search", "query": "tesco"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/search', {'query': 'tesco'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/search", {
  "query": "tesco"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/search", sandbase.Params{
	"query": "tesco",
})
```

Same call via the path form: `POST /v1/api/companies-house/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string |  | Kind.  |
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `query` | string | yes | Query.  |

## Details

The Companies House Search API retrieves public records for UK companies, officers, or disqualification notices matching a query string. It accepts a search term, an optional record kind filter, and a page number. Responses return a paginated list of matching entities with registration numbers, names, addresses, and status details.

### Use cases

- Locate a UK company registration number using an entity's current trading name.
- Identify organizations that previously operated under a specific historical name.
- Verify the registered office address and incorporation date of a business entity.
- Search public registry records for director disqualifications or individual officers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "tesco"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kind` | string | No | Kind. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "kind": "companies",
  "observed_at_ms": 1797128935607,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": 2,
    "next_url": "https://find-and-update.company-information.service.gov.uk/search/companies?q=tesco&page=2",
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [
    {
      "address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
      "company_number": "00445790",
      "company_type": null,
      "disqualification_id": null,
      "disqualification_kind": null,
      "dissolved_on": null,
      "incorporated_on": "27 November 1947",
      "kind": "company",
      "matching_previous_names": [
        "TESCO STORES (HOLDINGS) PUBLIC LIMITED COMPANY"
      ],
      "name": "TESCO PLC",
      "officer_id": null,
      "sic_codes": [],
      "status": null,
      "subtype": null,
      "summary": "TESCO PLC Matching previous names: TESCO STORES (HOLDINGS) PUBLIC LIMITED COMPANY 00445790 - Incorporated on 27 November 1947 Tesco House, Shire Park, Kestre...",
      "url": "https://find-and-update.company-information.service.gov.uk/company/00445790"
    }
  ],
  "returned": 20,
  "source_url": "https://find-and-update.company-information.service.gov.uk/search/companies?q=tesco&page=1",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `kind` | The category of records returned by the query, such as 'companies'. |
| `pagination.page` | Current page number for the search results. |
| `pagination.next_page` | Next page number available in pagination, or null if on the last page. |
| `returned` | Total count of record items contained in the current response page. |
| `records[].company_number` | Official registration identifier assigned to the company by Companies House. |
| `records[].name` | Registered legal entity name. |
| `records[].address` | Full registered office address formatted as a single string. |
| `records[].incorporated_on` | Entity incorporation date formatted as day, month, and year (for example, '27 November 1947'). |
| `records[].matching_previous_names[]` | Historical company name that triggered the search query match. |

### Notes

- Pagination is handled via the `page` parameter, which has a tool request bound of 1000.
- Results default to companies when the `kind` parameter is omitted.
- To retrieve comprehensive entity filings and details using a `company_number`, use [companies-house/company](/apis/companies-house/company).
- For complex queries filtered by specific incorporation dates or company status, use [companies-house/advanced-search](/apis/companies-house/advanced-search).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/search.json`](../../../catalog/models/companies-house/search.json) · Store page: https://www.sandbase.ai/model/companies-house/search
