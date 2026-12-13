# Companies House Advanced Search API: pricing, parameters and code examples

`companies-house/advanced-search` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search companies by name, free-text registered-office address, dates, status, type and one SIC code.

## Pricing

- **$0.01 per call** (USD)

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

This API searches UK companies using multi-criteria filters such as name substrings, registered office locations, incorporation and dissolution date ranges, company statuses, and industry codes. At least one substantive filter is required to perform a search. It returns matching company records on a paginated basis, with historical dissolution data available from 2010 onward.

### Use cases

- Identify companies incorporated within a specific date window under a targeted 5-digit SIC code.
- Filter entities located in a specific postal town or street using registered office address keywords.
- Locate dissolved businesses matching specific corporate structures and status criteria since 2010.
- Screen corporate names by including required keywords while filtering out specific naming variations.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "95592b75cb839091e95961c0fddcbd7da4ff6748d272bf25abeb9bf53f3c3c89",
      "capability": "companies/advanced_search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: name_includes: at least one substantive search filter is required",
        "status": 400
      },
      "feedbackRef": "adlW1AP4yf8",
      "feedbackToken": "v1.WyI5NTU5MmI3NWNiODM5MDkxZTk1OTYxYzBmZGRjYmQ3ZGE0ZmY2NzQ4ZDI3MmJmMjVhYmViOWJmNTNmM2MzYzg5IiwiZmluZC1hbmQtdXBkYXRlLWNvbXBhbnktaW5mb3JtYXRpb24tc2VydmljZS1nb3...",
      "provider": "find-and-update-company-information-service-gov-uk",
      "providerRequestId": "bacc241a-c9a1-4bd6-8c1a-43dd75cb87c4",
      "workflowRunId": "bacc241a-c9a1-4bd6-8c1a-43dd75cb87c4"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record. |
| `alexandria[].capability` | The capability or search operation that was executed. |
| `alexandria[].error.code` | String code indicating the category of query or validation failure. |
| `alexandria[].error.message` | Description of the validation failure, including the specific missing or rejected filters. |
| `alexandria[].error.status` | HTTP status code associated with the query execution error. |
| `alexandria[].provider` | Identifier of the upstream registry service that processed the search. |
| `alexandria[].workflowRunId` | Unique execution identifier for tracking the workflow run. |

### Notes

- At least one substantive search parameter (such as `name_includes` or `sic_code`) must be provided; sending an empty payload returns a 400 validation error.
- Results return up to 20 records per page via the `page` parameter, with total accessible results capped at 10,000.
- Dissolution search filters only cover records from 2010 onward, and all dates must use `YYYY-MM-DD` format.
- For basic text search without multi-criteria filters, refer to [companies-house/search](/apis/companies-house/search) or [companies-house/dissolved-search](/apis/companies-house/dissolved-search).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/advanced-search.json`](../../../catalog/models/companies-house/advanced-search.json) · Store page: https://www.sandbase.ai/model/companies-house/advanced-search
