# JLCPCB Parts Get Part API: pricing, parameters and code examples

`jlcpcb/get-part` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/get-part"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jlcpcb/get-part', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("jlcpcb/get-part", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "jlcpcb/get-part", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/jlcpcb/get-part` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mpn` | string |  | Manufacturer part number, e.g. STM32F103C8T6. Resolved to a C-number by an exact match on the search API; ambiguous MPNs resolve to the first exact match and warn.  |
| `url` | string |  | A jlcpcb.com/partdetail/... URL; the last path segment is the C-number.  |
| `component_code` | string |  | LCSC C-number, e.g. C5358. Pattern: ^[Cc][0-9]{1,12}$.  |

## Details

Full detail for one part from its JLCPCB detail page: identity, category, package, basic/extended type, stock, assembly and buy price breaks (USD), order quantities, attributes, MSL, ECCN, datasheet and related parts. Address the part by LCSC C-number, by manufacturer part number (resolved through an exact-match search), or by a pasted jlcpcb.com/partdetail URL. An unknown C-number is a not_found failure.

### When to use

After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/get-part" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `component_code` | string | No | LCSC C-number, e.g. C5358. Pattern: ^[Cc][0-9]{1,12}$. |
| `mpn` | string | No | Manufacturer part number, e.g. STM32F103C8T6. Resolved to a C-number by an exact match on the search API; ambiguous MPNs resolve to the first exact match and warn. |
| `url` | string | No | A jlcpcb.com/partdetail/... URL; the last path segment is the C-number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "dbebdd49c053a0d928880a671f1cb511de6e1a16f4ddfc0cc0ed58cb9518f81d",
      "capability": "electronic-components/get_part",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give exactly one of `component_code`, `mpn` or `url`",
        "status": 400
      },
      "feedbackRef": "akvWMHIqT06",
      "feedbackToken": "v1.WyJkYmViZGQ0OWMwNTNhMGQ5Mjg4ODBhNjcxZjFjYjUxMWRlNmUxYTE2ZjRkZGZjMGNjMGVkNThjYjk1MThmODFkIiwiamxjcGNiLWNvbSIsImVsZWN0cm9uaWMtY29tcG9uZW50cy9nZXRfcGFydCIsMT...",
      "provider": "jlcpcb-com",
      "providerRequestId": "eab6420c-d261-4d00-adc1-4ce0042f606c",
      "workflowRunId": "eab6420c-d261-4d00-adc1-4ce0042f606c"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from JLCPCB Parts through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/get-part.json`](../../../catalog/models/jlcpcb/get-part.json) · Store page: https://www.sandbase.ai/model/jlcpcb/get-part
