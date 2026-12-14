# UNGM Get Contract Award API: pricing, parameters and code examples

`ungm/get-contract-award` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_contract_awards, with a row's `contract_award_id`, or when given a `https://www.ungm.org/Public/ContractAward/<id>` URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/get-contract-award", "contract_award": "160009"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ungm/get-contract-award', {'contract_award': '160009'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ungm/get-contract-award", {
  "contract_award": "160009"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ungm/get-contract-award", sandbase.Params{
	"contract_award": "160009",
})
```

Same call via the path form: `POST /v1/api/ungm/get-contract-award` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `contract_award` | string | yes | UNGM contract award id (`160009`) or URL (`https://www.ungm.org/Public/ContractAward/160009`).  |

## Details

This API retrieves full details for a single United Nations contract award using its UNGM identifier or URL. It returns metadata including the award date, awarding organization, monetary value in USD, beneficiary countries, winning suppliers, contact points, and procurement descriptions. Pass either a numeric ID or a full UNGM contract award URL in the request parameter.

### Use cases

- Look up full procurement details for a specific award discovered via [ungm/search-contract-awards](/apis/ungm/search-contract-awards).
- Extract winning supplier names and designated contact emails for past UN agency procurements.
- Track contract awards and associated reference codes for specific beneficiary countries.
- Parse procurement award values in USD when published by the issuing organization.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ungm/get-contract-award" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contract_award": "160009"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `contract_award` | string | Yes | UNGM contract award id (`160009`) or URL (`https://www.ungm.org/Public/ContractAward/160009`). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "award_date": "2026-10-04",
  "contacts": [
    {
      "email": "pcrt@ilo.org",
      "fields": {
        "Contact email": "pcrt@ilo.org",
        "First name": "PROCUREMENT",
        "Last name": "PROCUREMENT"
      },
      "name": "PROCUREMENT"
    }
  ],
  "contract_award_id": 160009,
  "contract_value_usd": null,
  "countries": [
    "Palestine, State of"
  ],
  "description": "Dear Bidder,\nThe International Labour Office (hereinafter the “ILO”) is pleased to invite your company to submit an offer for this RFQ.\nTo enable you to prep...",
  "observed_at_ms": 1797168228528,
  "organization": "International Labour Organization",
  "reference": "rfx_8964_ROAS",
  "source_url": "https://www.ungm.org/Public/ContractAward/160009",
  "suppliers": [
    "Sky Advertising"
  ],
  "title": "RFQ/230/2026/ASF/ROAS- Event Management Services for a Refresher Mediation Training Workshop and Mediation Sessions for the National Tripartite Mediation Tea...",
  "unspsc_codes": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `contract_award_id` | The unique integer identifier assigned to the contract award by UNGM. |
| `award_date` | The date the contract was awarded, formatted as YYYY-MM-DD. |
| `contract_value_usd` | The published monetary value of the contract in USD, or null if undisclosed. |
| `organization` | The full name of the United Nations entity or agency that awarded the contract. |
| `reference` | The procurement solicitation or tender reference code assigned by the awarding agency. |
| `suppliers[]` | The list of supplier or vendor names awarded the contract. |
| `countries[]` | The beneficiary countries or territories where the contract activities take place. |
| `contacts[].email` | The direct or team email address for the award contact point. |
| `source_url` | The public UNGM web page URL corresponding to the contract award. |

### Notes

- Accepts either a raw numeric UNGM award ID (such as `160009`) or a full URL (`https://www.ungm.org/Public/ContractAward/160009`) in the `contract_award` parameter.
- Querying an invalid or nonexistent award identifier returns a not_found response.
- Use [ungm/search-contract-awards](/apis/ungm/search-contract-awards) to discover valid `contract_award_id` values across organizations, countries, and date ranges.
- Data comes from UNGM and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/get-contract-award.json`](../../../catalog/models/ungm/get-contract-award.json) · Store page: https://www.sandbase.ai/model/ungm/get-contract-award
