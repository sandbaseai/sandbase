# FCA Register Get Firm API: pricing, parameters and code examples

`fca-register/get-firm` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a firm_id or FRN (from search_firms, a controlled function or a register URL) and need the full regulatory record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/get-firm"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/get-firm', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/get-firm", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/get-firm", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fca-register/get-firm` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `frn` | string |  | Firm reference number (`122702`); resolved with one search call first Pattern: ^[0-9]{1,7}$.  |
| `url` | string |  | A register firm URL, https://register.fca.org.uk/s/firm?id=...  |
| `firm_id` | string |  | Register id of the firm (`001b000000MfF1EAAV`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$.  |
| `max_individuals` | number |  | How many current individuals to list (default 50, max 500); counts are always complete  |

## Details

Read one firm's register record (ShPo_LEX_Reg_FirmDetailController.initMethod) by register id, by FRN (resolved through the firm search) or from a pasted /s/firm?id= URL: identity and status, dates, Companies House number, client money permission, PSD/e-money/CBTL statuses, names, principal address, complaints contact address, regulators, permissions with their investment/customer-type conditions, requirements, disciplinary history, waivers, appointed representatives (current and previous), passport countries, clone firms and the firm's current individuals (first `max_individuals`, counts for the rest).

### When to use

You have a firm_id or FRN (from search_firms, a controlled function or a register URL) and need the full regulatory record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/get-firm" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `firm_id` | string | No | Register id of the firm (`001b000000MfF1EAAV`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$. |
| `frn` | string | No | Firm reference number (`122702`); resolved with one search call first Pattern: ^[0-9]{1,7}$. |
| `max_individuals` | number | No | How many current individuals to list (default 50, max 500); counts are always complete |
| `url` | string | No | A register firm URL, https://register.fca.org.uk/s/firm?id=... |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "appointed_representatives": {
    "current": [],
    "current_count": 0,
    "previous": [],
    "previous_count": 0
  },
  "business_type": "Regulated",
  "cbtl_status": null,
  "client_money_permission": "Not hold and not control client money",
  "clone_firms": [],
  "companies_house_number": "10825314",
  "complaints_contact": {
    "country": "UNITED KINGDOM",
    "county": null,
    "email": null,
    "lines": [
      "Barclays Bank UK PLC"
    ],
    "phone": "+44 02071169000",
    "postcode": "L7 9PQ",
    "town": "Liverpool",
    "website": null
  },
  "country_of_incorporation": "UNITED KINGDOM",
  "disciplinary_history": [],
  "dual_regulated": false,
  "emoney_status": "Authorised",
  "firm_id": "001b000003rt5wcAAA",
  "first_authorisation_date": "2017-08-18",
  "frn": "783115",
  "individuals": {
    "current": [
      {
        "controlled_functions": [
          "SMF3 Executive Director"
        ],
        "individual_id": "0034G00002irDIFQA2",
        "irn": "JXC70277",
        "name": "Judith Currie",
        "role_type": "Hybrid",
        "source_url": "https://register.fca.org.uk/s/individual?id=0034G00002irDIFQA2",
        "status": "Approved by regulator;Certified / assessed by firm",
        "status_code": "A"
      }
    ],
    "current_count": 3,
    "historic_count": 11
  },
  "name": "Barclays Security Trustee Limited",
  "observed_at_ms": 1791167073560,
  "other_names": [
    {
      "effective_from": "2017-08-18",
      "effective_to": null,
      "name": "Barclays Security Trustee Limited",
      "type": "Registered"
    }
  ],
  "passport_countries": [],
  "permissions": [
    {
      "activity": "Debt Administration",
      "category": "Consumer credit",
      "conditions": [],
      "effective_date": "2017-08-18"
    }
  ],
  "previous_names": [],
  "principal_address": {
    "country": "UNITED KINGDOM",
    "county": null,
    "email": "enquires@barclays.com",
    "lines": [
      "1 Churchill Place"
    ],
    "phone": "+44 02071161000",
    "postcode": "E14 5HP",
    "town": "London",
    "website": "http://www.barclays.com"
  },
  "psd_status": null,
  "register_status": "Authorised",
  "regulated_activity_category": "Consumer Credit",
  "regulators": [
    {
      "effective_date": "2017-08-18",
      "name": "Financial Conduct Authority",
      "termination_date": null
    }
  ],
  "requirements": [],
  "smcr_category": null,
  "source_url": "https://register.fca.org.uk/s/firm?id=001b000003rt5wcAAA",
  "status": "Authorised",
  "status_description": "A firm that is given permission to provide regulated products and services.",
  "status_effective_date": "2017-08-18",
  "trading_names": [],
  "waivers": []
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/get-firm.json`](../../../catalog/models/fca-register/get-firm.json) · Store page: https://www.sandbase.ai/model/fca-register/get-firm
