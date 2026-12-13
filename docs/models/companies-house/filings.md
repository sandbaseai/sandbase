# Companies House Filings API: pricing, parameters and code examples

`companies-house/filings` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read one filing-history page, optionally filtered by category, with annotations and stable document links.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/filings", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/filings', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/filings", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/filings", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/filings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `categories` | array |  | Categories.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

Read one filing-history page, optionally filtered by category, with annotations and stable document links.

### When to use

Read one filing-history page, optionally filtered by category, with annotations and stable document links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/filings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `categories` | array<string> | No | Categories. |
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [],
  "company_name": "TESCO PLC",
  "company_number": "00445790",
  "observed_at_ms": 1797128931210,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": 2,
    "next_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history?page=2",
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [
    {
      "annotations": [
        "GBP 394,736,734.71"
      ],
      "date": "24 Nov 2026",
      "description": "Cancellation of shares. Statement of capital on 23 November 2026 GBP 394,736,734.71",
      "documents": [
        {
          "format": "pdf",
          "label": "View PDF",
          "transaction_id": "MzU1NzY4MTAxM2FkaXF6a2N4",
          "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NzY4MTAxM2FkaXF6a2N4/document?format=pdf&download=0"
        }
      ],
      "page_count": 4,
      "type": "SH06"
    }
  ],
  "returned": 25,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history?page=1",
  "state": "found"
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/filings.json`](../../../catalog/models/companies-house/filings.json) · Store page: https://www.sandbase.ai/model/companies-house/filings
