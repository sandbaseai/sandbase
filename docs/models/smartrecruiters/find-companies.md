# SmartRecruiters Find Companies API: pricing, parameters and code examples

`smartrecruiters/find-companies` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

When you know an employer's name but not its SmartRecruiters identifier.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/find-companies", "query": "bosch"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('smartrecruiters/find-companies', {'query': 'bosch'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("smartrecruiters/find-companies", {
  "query": "bosch"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "smartrecruiters/find-companies", sandbase.Params{
	"query": "bosch",
})
```

Same call via the path form: `POST /v1/api/smartrecruiters/find-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Company name or part of it.  |

## Details

Companies whose SmartRecruiters name matches the query (up to 100), with the identifier every other function takes.

### When to use

When you know an employer's name but not its SmartRecruiters identifier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/find-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bosch"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Company name or part of it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 4,
  "items": [
    {
      "careers_url": "https://jobs.smartrecruiters.com/BoschGroup",
      "identifier": "BoschGroup",
      "name": "Bosch Group"
    }
  ],
  "observed_at_ms": 1792696293853,
  "query": "bosch",
  "source": "smartrecruiters.com"
}
```

### Notes

- Data comes from SmartRecruiters through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/find-companies.json`](../../../catalog/models/smartrecruiters/find-companies.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/find-companies
