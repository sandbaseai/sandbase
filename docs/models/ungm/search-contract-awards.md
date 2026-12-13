# UNGM Search Contract Awards API: pricing, parameters and code examples

`ungm/search-contract-awards` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find who won UN contracts, by supplier name, agency, country or award window; pass a row's `contract_award_id` to get_contract_award for the full award with contract value, description, suppliers, contacts and…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/search-contract-awards"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ungm/search-contract-awards', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ungm/search-contract-awards", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ungm/search-contract-awards", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ungm/search-contract-awards` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 15 rows.  |
| `sort` | string |  | Sort.  |
| `title` | string |  | Title.  |
| `agencies` | array |  | Awarding UN organizations: abbreviation as shown on UNGM (`ILO`, case-insensitive) or numeric UNGM agency id.  |
| `award_to` | string |  | Latest award date, ISO `YYYY-MM-DD`. Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `supplier` | string |  | Text the supplier name must contain, e.g. `Siemens`.  |
| `countries` | array |  | Beneficiary countries or territories: English name as listed on UNGM or numeric UNGM country id.  |
| `reference` | string |  | Reference.  |
| `award_from` | string |  | Earliest award date, ISO `YYYY-MM-DD`. Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `description` | string |  | Description.  |
| `supplier_countries` | array |  | Supplier countries: English name as listed on UNGM or numeric UNGM country id.  |

## Details

Search contract awards published by UN organizations on UNGM, 15 per page: title, description, reference and supplier text, award date range, awarding agencies (abbreviation or id), beneficiary and supplier countries (name or id). Each row carries the contract award id, title, supplier, award date, agency abbreviation, reference and beneficiary country.

### When to use

To find who won UN contracts, by supplier name, agency, country or award window; pass a row's `contract_award_id` to get_contract_award for the full award with contract value, description, suppliers, contacts and UNSPSC codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ungm/search-contract-awards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agencies` | array<string> | No | Awarding UN organizations: abbreviation as shown on UNGM (`ILO`, case-insensitive) or numeric UNGM agency id. |
| `award_from` | string | No | Earliest award date, ISO `YYYY-MM-DD`. Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `award_to` | string | No | Latest award date, ISO `YYYY-MM-DD`. Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `countries` | array<string> | No | Beneficiary countries or territories: English name as listed on UNGM or numeric UNGM country id. |
| `description` | string | No | Description. |
| `page` | number | No | 1-based page of 15 rows. |
| `reference` | string | No | Reference. |
| `sort` | string | No | Sort. |
| `supplier` | string | No | Text the supplier name must contain, e.g. `Siemens`. |
| `supplier_countries` | array<string> | No | Supplier countries: English name as listed on UNGM or numeric UNGM country id. |
| `title` | string | No | Title. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 15,
  "has_next": false,
  "next_page": null,
  "observed_at_ms": 1797168229146,
  "page": 1,
  "page_size": 15,
  "query": {
    "agency_ids": [],
    "award_from": null,
    "award_to": null,
    "country_ids": [],
    "description": null,
    "page": 1,
    "reference": null,
    "sort": "award_date_desc",
    "supplier": null,
    "supplier_country_ids": [],
    "title": null
  },
  "records": [
    {
      "agency": "ILO",
      "award_date": "2026-12-13",
      "beneficiary_country": "Lao People's Democratic Republic",
      "contract_award_id": 162193,
      "reference": "rfx_13688_ROAP",
      "source_url": "https://www.ungm.org/Public/ContractAward/162193",
      "supplier": "SATGURU TRAVEL AND TOURS CO LTD",
      "title": "Light RFQ: for Transportation service provider (flight and train tickets, car rental) in Xiengkhouang, Oudomxay and Phongsaly provinces, Lao PDR"
    }
  ],
  "source_url": "https://www.ungm.org/Public/ContractAward",
  "total_count": 0
}
```

### Notes

- Data comes from UNGM through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/search-contract-awards.json`](../../../catalog/models/ungm/search-contract-awards.json) · Store page: https://www.sandbase.ai/model/ungm/search-contract-awards
