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

This endpoint returns the full regulatory register record for a financial firm listed on the UK Financial Conduct Authority (FCA) register. It requires either an internal firm identifier, a numeric Firm Reference Number (FRN), or a direct FCA register URL. The returned payload includes regulatory statuses, permissions, conditions, disciplinary actions, appointed representatives, and approved individuals.

### Use cases

- Verify whether a firm holds valid FCA authorization and specific client money permissions during partner due diligence.
- Inspect regulatory requirements, restrictions, and historical enforcement fines levied against an entity.
- Map out a firm's current and previous appointed representatives and tied agents.
- Check known clone firm warnings associated with an entity to protect against impersonation fraud.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/get-firm" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"firm_id": "001b000000MfF1EAAV"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "appointed_representatives": {
    "current": [
      {
        "effective_date": "2017-08-14",
        "firm_id": "001b000003wQTsSAAW",
        "frn": "786625",
        "insurance_mediation": true,
        "name": "Barclays Execution Services Limited",
        "sub_type": "Full",
        "termination_date": null,
        "tied_agent": false
      }
    ],
    "current_count": 2,
    "previous": [
      {
        "effective_date": "2016-02-10",
        "firm_id": "001b000003ILFVpAAP",
        "frn": "736119",
        "insurance_mediation": false,
        "name": "Barclays Mercantile Business Finance Limited",
        "sub_type": "Full",
        "termination_date": "2021-06-30",
        "tied_agent": false
      }
    ],
    "previous_count": 10
  },
  "business_type": "Regulated",
  "cbtl_status": "Registered",
  "client_money_permission": "Control but not hold client money",
  "clone_firms": [
    {
      "date_added": "2019-11-11",
      "name": "Aproch Bank (clone of FCA firm)",
      "status": "Active"
    }
  ],
  "companies_house_number": "01026167",
  "complaints_contact": {
    "country": "UNITED KINGDOM",
    "county": "Northamptonshire",
    "email": null,
    "lines": [
      "1234 Pavilion Drive"
    ],
    "phone": "+44 02071161000",
    "postcode": "NN4 7SG",
    "town": "Northampton",
    "website": null
  },
  "country_of_incorporation": "UNITED KINGDOM",
  "disciplinary_history": [
    {
      "date": "2009-09-08",
      "details": "On 19 August 2009, the FSA imposed a penalty on Barclays Bank plc and Barclays Capital Securities Limited (\"Barclays\") of £2,450,000 (discounted from £3,500,...",
      "enforcement_type": "FSMA",
      "type": "Fines"
    }
  ],
  "dual_regulated": true,
  "emoney_status": "Authorised",
  "firm_id": "001b000000MfF1EAAV",
  "first_authorisation_date": "2001-12-01",
  "frn": "122702",
  "individuals": {
    "current": [
      {
        "controlled_functions": [
          "SMF24 Chief Operations"
        ],
        "individual_id": "003Sk00000EgNoCIAV",
        "irn": "LXM00722",
        "name": "Leonhard Felix Muller",
        "role_type": "Approved Person",
        "source_url": "https://register.fca.org.uk/s/individual?id=003Sk00000EgNoCIAV",
        "status": "Approved by regulator",
        "status_code": "A"
      }
    ],
    "current_count": 3276,
    "historic_count": 4000
  },
  "name": "Barclays Bank Plc",
  "observed_at_ms": 1797263124177,
  "other_names": [
    {
      "effective_from": "2001-12-01",
      "effective_to": null,
      "name": "Barclays Bank Plc",
      "type": "Registered"
    }
  ],
  "passport_countries": [
    "GIBRALTAR"
  ],
  "permissions": [
    {
      "activity": "Accepting Deposits",
      "category": "Banking",
      "conditions": [
        {
          "type": "Customer Type",
          "values": [
            "All"
          ]
        }
      ],
      "effective_date": "2001-12-01"
    }
  ],
  "previous_names": [
    {
      "effective_from": "1995-12-18",
      "effective_to": "2025-11-18",
      "name": "Barclays Bank Plc",
      "type": "Registered"
    }
  ],
  "principal_address": {
    "country": "UNITED KINGDOM",
    "county": null,
    "email": "enquires@barclays.com",
    "lines": [
      "1 Churchill Place"
    ],
    "phone": "+44 2071161000",
    "postcode": "E14 5HP",
    "town": "London",
    "website": "www.barclays.com"
  },
  "psd_status": "PSD2 Excluded",
  "register_status": "Authorised",
  "regulated_activity_category": "Designated Investment Business",
  "regulators": [
    {
      "effective_date": "2013-04-01",
      "name": "Financial Conduct Authority",
      "termination_date": null
    }
  ],
  "requirements": [
    {
      "effective_date": "2020-03-23",
      "financial_promotion": false,
      "id": "a2P4G000002PXUGUA4",
      "non_standard": true,
      "reference": "OR-0170047",
      "short_description": "Written Notice - Market Risk Consolidation",
      "text": "REQUIREMENTS RELEVANT TO THE MARKET RISK CONSOLIDATION PERMISSION THAT THE FIRM HAS SOUGHT AND THE PRA IMPOSES UNDER SECTION 55M (5) OF THE ACT\n\n1.This Marke..."
    }
  ],
  "smcr_category": "UK Banks",
  "source_url": "https://register.fca.org.uk/s/firm?id=001b000000MfF1EAAV",
  "status": "Authorised",
  "status_description": "A firm that is given permission to provide regulated products and services.",
  "status_effective_date": "2001-12-01",
  "trading_names": [
    "Barclaycard"
  ],
  "waivers": [
    {
      "document_name": "A4823494P.pdf",
      "id": "a3k0X000000NeyEQAS",
      "rules": [
        {
          "handbook": "CRR",
          "rule": "Ar 313"
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `firm_id` | The unique 15- or 18-character identifier assigned to the firm in the register. |
| `frn` | The firm's official numeric Firm Reference Number. |
| `register_status` | The firm's current status on the register, such as Authorised. |
| `client_money_permission` | The firm's authorized capability for holding or controlling client money. |
| `permissions[].activity` | Name of the regulated financial activity the firm is permitted to conduct. |
| `permissions[].conditions[].values` | Specific customer types, investment types, or limitations applied to the permitted activity. |
| `disciplinary_history[].details` | Text description of regulatory enforcement actions, penalties, or fines. |
| `appointed_representatives.current[].frn` | Firm Reference Number of an active appointed representative operating under this firm's authorization. |
| `clone_firms[].name` | Name and description of an unauthorized clone firm identified by the regulator. |
| `individuals.current_count` | Total count of active approved individuals associated with the firm. |

### Notes

- Lookup can be performed using `firm_id`, `frn`, or `url`; firms can be located beforehand via [search-firms](/apis/fca-register/search-firms).
- The `max_individuals` parameter restricts the number of individual profiles returned in `individuals.current` (default 50, maximum 500), but `current_count` and `historic_count` always reflect actual totals.
- Individual profile records listed under `individuals.current` can be inspected in detail using [get-individual](/apis/fca-register/get-individual) with the `individual_id`.
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/get-firm.json`](../../../catalog/models/fca-register/get-firm.json) · Store page: https://www.sandbase.ai/model/fca-register/get-firm
