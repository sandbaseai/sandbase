# UNGM Get Contract Award API: pricing, parameters and code examples

`ungm/get-contract-award` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_contract_awards, with a row's `contract_award_id`, or when given a `https://www.ungm.org/Public/ContractAward/<id>` URL.

## Pricing

- **$0.01 per call** (USD)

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

Full UN contract award by UNGM contract award id or URL: title, awarding organization (full name), reference, award date, contract value in USD when published, description, beneficiary countries, suppliers, contacts and UNSPSC codes.

### When to use

After search_contract_awards, with a row's `contract_award_id`, or when given a `https://www.ungm.org/Public/ContractAward/<id>` URL. An unknown id is not_found.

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

### Notes

- Data comes from UNGM through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/get-contract-award.json`](../../../catalog/models/ungm/get-contract-award.json) · Store page: https://www.sandbase.ai/model/ungm/get-contract-award
