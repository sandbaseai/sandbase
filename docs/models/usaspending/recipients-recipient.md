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

### Notes

- Data comes from USAspending through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usaspending/recipients-recipient.json`](../../../catalog/models/usaspending/recipients-recipient.json) · Store page: https://www.sandbase.ai/model/usaspending/recipients-recipient
