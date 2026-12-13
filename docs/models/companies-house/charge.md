# Companies House Charge API: pricing, parameters and code examples

`companies-house/charge` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read a returned charge identifier, dates, status, entitled parties, particulars and filing links.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/charge", "charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE", "company_number": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/charge', {'charge_id': '5QU1lSudRI2jTIfUv_AOVxfLxVE', 'company_number': '00445790'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/charge", {
  "charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE",
  "company_number": "00445790"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/charge", sandbase.Params{
	"charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE",
	"company_number": "00445790",
})
```

Same call via the path form: `POST /v1/api/companies-house/charge` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `charge_id` | string | yes | Pattern: ^[A-Za-z0-9_-]{1,200}$.  |
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

Read a returned charge identifier, dates, status, entitled parties, particulars and filing links.

### When to use

Read a returned charge identifier, dates, status, entitled parties, particulars and filing links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/charge" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE", "company_number": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `charge_id` | string | Yes | Pattern: ^[A-Za-z0-9_-]{1,200}$. |
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "charge": {
    "amount_secured": "All sums due or to become due under the terms of the aforementioned instrument creating or evidencing the charge",
    "charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE",
    "created_on": "4 November 2009",
    "delivered_on": "6 November 2009",
    "documents": [
      {
        "label": "View PDF",
        "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzAwMjU2MDE2MWFkaXF6a2N4/document?format=pdf&download=0"
      }
    ],
    "fields": [
      {
        "label": "Created",
        "value": "4 November 2009"
      }
    ],
    "particulars": "Right title benefit and interest in and to the account being the euro designated account in the name of the company with sort code 40-05-15 account number 67...",
    "persons_entitled": [
      "Tesco Trustee Company of Ireland Limited as Trustee of the Tesco Ireland Limited Senior Executive Pension Scheme"
    ],
    "status": "Outstanding",
    "title": "Account security agreement",
    "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges/5QU1lSudRI2jTIfUv_AOVxfLxVE"
  },
  "company_name": "TESCO PLC",
  "company_number": "00445790",
  "observed_at_ms": 1797128926700,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges/5QU1lSudRI2jTIfUv_AOVxfLxVE",
  "state": "found"
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/charge.json`](../../../catalog/models/companies-house/charge.json) · Store page: https://www.sandbase.ai/model/companies-house/charge
