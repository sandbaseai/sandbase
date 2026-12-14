# FCA Register Search Funds API: pricing, parameters and code examples

`fca-register/search-funds` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You know (part of) a fund or umbrella name or a PRN and need its status, structure or the `fund_id` that get_fund takes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/search-funds", "query": "122702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/search-funds', {'query': '122702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/search-funds", {
  "query": "122702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/search-funds", sandbase.Params{
	"query": "122702",
})
```

Same call via the path form: `POST /v1/api/fca-register/search-funds` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of the client-side slice  |
| `query` | string | yes | Fund name or product reference number (PRN); matched case-insensitively  |
| `page_size` | number |  | Rows per page (default 20)  |

## Details

Search funds / collective investment schemes (ShPo_LEX_Reg_SearchController.getProducts) by name or product reference number. The register returns every match at once; `page`/`page_size` slice that list (default 20 rows). No match is a successful empty result (total 0).

### When to use

You know (part of) a fund or umbrella name or a PRN and need its status, structure or the `fund_id` that get_fund takes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/search-funds" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "122702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page of the client-side slice |
| `page_size` | number | No | Rows per page (default 20) |
| `query` | string | Yes | Fund name or product reference number (PRN); matched case-insensitively |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "next_page": 2,
  "observed_at_ms": 1791167110468,
  "page": 1,
  "page_size": 5,
  "query": "Vanguard",
  "results": [
    {
      "fund_id": "a3hSk000000N8sxIAC",
      "legislative_reference": "Section 271A Recognition of a CIS (Overseas Funds Regime)",
      "long_name": "Vanguard Funds PLC",
      "name": "Vanguard Funds PLC",
      "prn": "1059349",
      "product_type": "SICAV",
      "register_status": "Recognised",
      "source_url": "https://register.fca.org.uk/s/product?id=a3hSk000000N8sxIAC",
      "status": "Recognised",
      "structure_type": "Umbrella"
    }
  ],
  "total": 144
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/search-funds.json`](../../../catalog/models/fca-register/search-funds.json) · Store page: https://www.sandbase.ai/model/fca-register/search-funds
