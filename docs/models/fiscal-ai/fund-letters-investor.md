# Fiscal.ai Fund Letters Investor API: pricing, parameters and code examples

`fiscal-ai/fund-letters-investor` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to understand how a firm invests before weighting what it says about a company.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-investor", "investorId": "<investorId>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-investor', {'investorId': '<investorId>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-investor", {
  "investorId": "<investorId>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-investor", sandbase.Params{
	"investorId": "<investorId>",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-investor` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `investorId` | string | yes | Investor id, from fund-letters/investors. Permanent.  |

## Details

One firm's full fund-letters profile.

### When to use

Call to understand how a firm invests before weighting what it says about a company. The profile is derived from its own letters rather than from marketing material.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-investor" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"investorId": "<investorId>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `investorId` | string | Yes | Investor id, from fund-letters/investors. Permanent. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "investor": {},
  "profile": {},
  "stats": {},
  "funds": [],
  "letters": []
}
```

### Notes

- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-investor.json`](../../../catalog/models/fiscal-ai/fund-letters-investor.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-investor
