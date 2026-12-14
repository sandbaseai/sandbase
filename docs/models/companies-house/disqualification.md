# Companies House Disqualification API: pricing, parameters and code examples

`companies-house/disqualification` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/disqualification", "id": "354kFTeGMQLnUTrczYjZhoqtVPw", "kind": "natural"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/disqualification', {'id': '354kFTeGMQLnUTrczYjZhoqtVPw', 'kind': 'natural'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/disqualification", {
  "id": "354kFTeGMQLnUTrczYjZhoqtVPw",
  "kind": "natural"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/disqualification", sandbase.Params{
	"id": "354kFTeGMQLnUTrczYjZhoqtVPw",
	"kind": "natural",
})
```

Same call via the path form: `POST /v1/api/companies-house/disqualification` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Pattern: ^[A-Za-z0-9_-]{1,200}$.  |
| `kind` | string | yes | Kind.  |

## Details

Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification.

### When to use

Read a returned natural-person or corporate disqualification record, preserving the published sanction/order/undertaking classification.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/disqualification" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "354kFTeGMQLnUTrczYjZhoqtVPw", "kind": "natural"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Pattern: ^[A-Za-z0-9_-]{1,200}$. |
| `kind` | string | Yes | Kind. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "fields": [
    {
      "label": "Address provided by the disqualifying authority",
      "value": "4-Y Lesnoy Per, D. 4, Office 429, Moscow, Russia, 125047"
    }
  ],
  "id": "354kFTeGMQLnUTrczYjZhoqtVPw",
  "kind": "corporate",
  "name": "LLC SMITH",
  "observed_at_ms": 1789834000000,
  "records": [
    {
      "fields": [
        {
          "label": "Address provided by the disqualifying authority",
          "value": "4-Y Lesnoy Per, D. 4, Office 429, Moscow, Russia, 125047"
        }
      ],
      "title": "Sanction"
    }
  ],
  "returned": 1,
  "source_url": "https://find-and-update.company-information.service.gov.uk/disqualified-officers/corporate/354kFTeGMQLnUTrczYjZhoqtVPw",
  "state": "found"
}
```

### Notes

- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/disqualification.json`](../../../catalog/models/companies-house/disqualification.json) · Store page: https://www.sandbase.ai/model/companies-house/disqualification
