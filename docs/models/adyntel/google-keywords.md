# Adyntel Google Keywords API: pricing, parameters and code examples

`adyntel/google-keywords` · data API · Adyntel · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.112 per call · **Modes:** sync

Compare paid and organic keyword counts, traffic, budget, and CPC for one domain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.112)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adyntel/google-keywords", "company_domain": "tesla"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('adyntel/google-keywords', {'company_domain': 'tesla'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("adyntel/google-keywords", {
  "company_domain": "tesla"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "adyntel/google-keywords", sandbase.Params{
	"company_domain": "tesla",
})
```

Same call via the path form: `POST /v1/api/adyntel/google-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Must be 1. Omit it to return 1.  |
| `language` | string |  | Language name for the overview. Omit it to return English.  |
| `company_domain` | string | yes | Company hostname, such as tesla.com.  |

## Details

One overview. organic and paid hold counts, traffic, and, for paid, estimated budget and CPC. The percentage objects split those counts.

### When to use

Compare paid and organic keyword counts, traffic, budget, and CPC for one domain. 10 credits when the overview comes back. HTTP 204 costs nothing. The page size is 1.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/adyntel/google-keywords" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_domain": "tesla"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_domain` | string | Yes | Company hostname, such as tesla.com. |
| `language` | string | No | Language name for the overview. Omit it to return English. |
| `limit` | number | No | Must be 1. Omit it to return 1. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic": {},
  "organic_percentages": {},
  "paid": {},
  "paid_percentages": {}
}
```

### Notes

- Data comes from Adyntel and is returned as the source publishes it.

### Pricing

$0.112 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/adyntel/google-keywords.json`](../../../catalog/models/adyntel/google-keywords.json) · Store page: https://www.sandbase.ai/model/adyntel/google-keywords
