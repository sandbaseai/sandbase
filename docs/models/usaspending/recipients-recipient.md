# USAspending Recipients Recipient API: pricing, parameters and code examples

`usaspending/recipients-recipient` · data API · USAspending · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Recipient profile by USAspending recipient_id (hash with -C/-P/-R level) or 12-character UEI: names, identifiers, parent, business types, location and transaction obligations for the latest 12 months or a fiscal year,…

## Pricing

- **$0.01 per call** (USD)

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

This API retrieves profile and obligation data for a federal award recipient, including identifiers, business classifications, location details, and parent organization links. Requests require either a USAspending recipient ID or a 12-character Unique Entity Identifier (UEI). It can calculate obligations for the trailing 12 months or return breakdowns for specified fiscal years.

### Use cases

- Analyzing an organization's annual federal obligation trends across specific fiscal years.
- Validating recipient entity details and registered business types using their 12-character UEI.
- Mapping parent-subsidiary corporate structures for federal contractors and grantees.
- Auditing trailing 12-month federal funding received by a specific vendor.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "14bf770c77d0337bcbd036878c0479d944bbb278ad70d7df7a5a2978608ab540",
      "capability": "recipients/recipient",
      "error": {
        "code": "missing_option",
        "message": "recipients/recipient requires one of recipient_id or uei.",
        "status": 400
      },
      "feedbackRef": "alBe7w-F-WC",
      "feedbackToken": "v1.WyIxNGJmNzcwYzc3ZDAzMzdiY2JkMDM2ODc4YzA0NzlkOTQ0YmJiMjc4YWQ3MGQ3ZGY3YTVhMjk3ODYwOGFiNTQwIiwidXNhc3BlbmRpbmctZ292IiwicmVjaXBpZW50cy9yZWNpcGllbnQiLDE3OTcxNj...",
      "provider": "usaspending-gov"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution transaction. |
| `alexandria[].capability` | The API endpoint identifier handling the query, such as recipients/recipient. |
| `alexandria[].error.code` | Machine-readable string code indicating the failure reason, such as missing_option. |
| `alexandria[].error.message` | Text explanation detailing the parameter validation or execution issue. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for a bad request. |
| `alexandria[].feedbackRef` | Alphanumeric reference token used for operational logging and request tracking. |
| `alexandria[].provider` | Identifies the underlying data platform provider, such as usaspending-gov. |

### Notes

- Requests require either recipient_id (a 36-character UUID followed by -C, -P, or -R) or a 12-character alphanumeric uei.
- Using uei triggers an upstream search lookup that increases latency; use recipient_id directly when known.
- Specify fiscal_year for a single period's headline totals, or pass an array of numbers in fiscal_years to break down historical obligations.
- For individual contract or grant details associated with a recipient, query [usaspending/awards-award-search](/apis/usaspending/awards-award-search) or [usaspending/awards-transactions](/apis/usaspending/awards-transactions).
- Data comes from USAspending and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/recipients-recipient.json`](../../../catalog/models/usaspending/recipients-recipient.json) · Store page: https://www.sandbase.ai/model/usaspending/recipients-recipient
