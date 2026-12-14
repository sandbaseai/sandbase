# Fiscal.ai Fund Letters Detail API: pricing, parameters and code examples

`fiscal-ai/fund-letters-detail` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call for what one letter actually argued.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-detail", "letterId": "<letterId>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-detail', {'letterId': '<letterId>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-detail", {
  "letterId": "<letterId>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-detail", sandbase.Params{
	"letterId": "<letterId>",
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `letterId` | string | yes | Letter id, from fund-letters/list.  |

## Details

One fund letter, extracted.

### When to use

Call for what one letter actually argued. The narrative sections are the investor's own words; the theses are the extraction, and each names what it was based on so a thin mention is not mistaken for a conviction.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"letterId": "<letterId>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `letterId` | string | Yes | Letter id, from fund-letters/list. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "letterId": "<letterId>",
  "investor": {},
  "fund": {},
  "reportPeriod": "<reportPeriod>",
  "publicationDate": "<publicationDate>",
  "letterType": "<letterType>",
  "marketBackdrop": "<marketBackdrop>",
  "portfolioPositioning": "<portfolioPositioning>",
  "performanceSummary": "<performanceSummary>",
  "performanceFigures": [],
  "theses": [],
  "keyTopics": [],
  "reportPeriodYear": 0,
  "reportPeriodQuarter": 0,
  "reportPeriodType": "<reportPeriodType>",
  "periodLabel": "<periodLabel>",
  "title": "<title>"
}
```

### Notes

- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-detail.json`](../../../catalog/models/fiscal-ai/fund-letters-detail.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-detail
