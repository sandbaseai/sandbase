# USAspending Recipients Recipient API: pricing, parameters and code examples

`usaspending/recipients-recipient` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Recipient profile by USAspending recipient_id (hash with -C/-P/-R level) or 12-character UEI: names, identifiers, parent, business types, location and transaction obligations for the latest 12 months or a fiscal year,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/recipients-recipient"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usaspending/recipients-recipient', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usaspending/recipients-recipient", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usaspending/recipients-recipient", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/usaspending/recipients-recipient` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `uei` | string |  | Resolved through the recipient list endpoint (several seconds upstream); prefer recipient_id when known. Pattern: ^[A-Za-z0-9]{12}$.  |
| `fiscal_year` | number |  | Period for the headline totals; omitted = latest trailing 12 months.  |
| `fiscal_years` | array |  | Fiscal years to break obligations down by (one upstream request each).  |
| `recipient_id` | string |  | Pattern: ^[0-9a-fA-F-]{36}-[CPRcpr]$.  |

## Details

Recipient profile by USAspending recipient_id (hash with -C/-P/-R level) or 12-character UEI: names, identifiers, parent, business types, location and transaction obligations for the latest 12 months or a fiscal year, plus per-fiscal-year obligations for the years requested.

### When to use

Recipient profile by USAspending recipient_id (hash with -C/-P/-R level) or 12-character UEI: names, identifiers, parent, business types, location and transaction obligations for the latest 12 months or a fiscal year, plus per-fiscal-year obligations for the years requested.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usaspending/recipients-recipient" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fiscal_year` | number | No | Period for the headline totals; omitted = latest trailing 12 months. |
| `fiscal_years` | array<number> | No | Fiscal years to break obligations down by (one upstream request each). |
| `recipient_id` | string | No | Pattern: ^[0-9a-fA-F-]{36}-[CPRcpr]$. |
| `uei` | string | No | Resolved through the recipient list endpoint (several seconds upstream); prefer recipient_id when known. Pattern: ^[A-Za-z0-9]{12}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "next_cursor": null,
  "records": [
    {
      "alternate_names": [
        "GENERAL DYNAMICS CORPORATION"
      ],
      "amount_unit": {
        "basis": "transaction-level obligations summed over the requested period (latest = trailing 12 months; a fiscal year = Oct 1 to Sep 30)",
        "currency": "USD",
        "scale": "1"
      },
      "business_types": [
        "category_business"
      ],
      "duns": "008016958",
      "location": {
        "address_line1": "1 LOCKHEED BLVD",
        "address_line2": null,
        "city_name": "FORT WORTH",
        "congressional_code": "12",
        "country_code": "USA",
        "country_name": "UNITED STATES",
        "county_name": null,
        "foreign_postal_code": null,
        "foreign_province": null,
        "state_code": "TX",
        "zip4": "3619",
        "zip5": "76108"
      },
      "name": "LOCKHEED MARTIN CORPORATION",
      "obligations_by_fiscal_year": [],
      "observed_at_ms": 1789444592871,
      "parent_duns": "834951691",
      "parent_name": "LOCKHEED MARTIN CORPORATION",
      "parent_recipient_id": "8e2862a3-62bd-4514-180d-47f089a24644-P",
      "parent_uei": "JSQTW5L2SSM1",
      "parents": [
        {
          "duns": "834951691",
          "name": "LOCKHEED MARTIN CORPORATION",
          "recipient_id": "8e2862a3-62bd-4514-180d-47f089a24644-P",
          "uei": "JSQTW5L2SSM1"
        }
      ],
      "period": "latest",
      "recipient_id": "6cf5fb1b-4988-d087-5dc1-70939d8fc6c4-C",
      "recipient_level": "C",
      "source_url": "https://www.usaspending.gov/recipient/6cf5fb1b-4988-d087-5dc1-70939d8fc6c4-C/latest",
      "source_vintage": "2026-09-14",
      "total_face_value_loan_amount": "0.0",
      "total_face_value_loan_transactions": 0,
      "total_transaction_amount": "28688875586.97",
      "total_transactions": 1559,
      "uei": "G4KDGE4JFFK7"
    }
  ],
  "retrieved_at": "2026-09-15T03:56:32Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2026-09-14",
  "source_url": "https://api.usaspending.gov/api/v2/recipient/6cf5fb1b-4988-d087-5dc1-70939d8fc6c4-C/?year=latest",
  "units": {
    "basis": "nominal dollars as published by USAspending",
    "currency": "USD",
    "scale": "1"
  },
  "upstream_requests": 2,
  "warnings": []
}
```

### Notes

- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/recipients-recipient.json`](../../../catalog/models/usaspending/recipients-recipient.json) · Store page: https://www.sandbase.ai/model/usaspending/recipients-recipient
