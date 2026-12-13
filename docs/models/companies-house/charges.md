# Companies House Charges API: pricing, parameters and code examples

`companies-house/charges` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read one company-charge page, optionally outstanding charges only.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/charges", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/charges', {'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/charges", {
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/charges", sandbase.Params{
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/charges` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |
| `outstanding_only` | boolean |  | Outstanding only.  |

## Details

Read one company-charge page, optionally outstanding charges only.

### When to use

Read one company-charge page, optionally outstanding charges only.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/charges" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |
| `outstanding_only` | boolean | No | Outstanding only. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "TESCO PLC",
  "company_number": "00445790",
  "count_summary": "9 charges registered",
  "observed_at_ms": 1797128926768,
  "outstanding_only": false,
  "pagination": {
    "end_reason": "no_next_link",
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": null,
    "next_url": null,
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [
    {
      "amount_secured": null,
      "charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE",
      "created_on": "4 November 2009",
      "delivered_on": "6 November 2009",
      "documents": [],
      "fields": [
        {
          "label": "Created",
          "value": "4 November 2009"
        }
      ],
      "particulars": "Right title benefit and interest in and to the account…",
      "persons_entitled": [
        "Tesco Trustee Company of Ireland Limited as Trustee of the Tesco Ireland Limited Senior Executive Pension Scheme"
      ],
      "status": "Outstanding",
      "title": "Account security agreement",
      "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges/5QU1lSudRI2jTIfUv_AOVxfLxVE"
    }
  ],
  "returned": 9,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges?page=1",
  "state": "found"
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/charges.json`](../../../catalog/models/companies-house/charges.json) · Store page: https://www.sandbase.ai/model/companies-house/charges
