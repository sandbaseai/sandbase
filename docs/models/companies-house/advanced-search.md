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

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/advanced-search.json`](../../../catalog/models/companies-house/advanced-search.json) · Store page: https://www.sandbase.ai/model/companies-house/advanced-search
