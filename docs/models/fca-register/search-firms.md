# FCA Register Search Firms API: pricing, parameters and code examples

`fca-register/search-firms` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know (part of) a firm's name or its FRN and need its status, sectors, permission categories or the `firm_id` that get_firm takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/search-firms", "query": "122702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/search-firms', {'query': '122702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/search-firms", {
  "query": "122702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/search-firms", sandbase.Params{
	"query": "122702",
})
```

Same call via the path form: `POST /v1/api/fca-register/search-firms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; the response's `next_page` is the continuation  |
| `query` | string | yes | Firm name or firm reference number (FRN), e.g. `Barclays` or `122702`  |
| `page_size` | number |  | Rows per page (default 20)  |
| `include_unauthorised` | boolean |  | Also list unauthorised firms, clones and scam warnings the register hides by default (default false)  |

## Details

Search the register's firms (ShPo_LEX_Reg_SearchController.getFirmDetails) by name or firm reference number, one server page at a time (default 20 rows). Unauthorised and clone firms are hidden unless `include_unauthorised` is true. A query that matches nothing is a successful empty page (total 0).

### When to use

You know (part of) a firm's name or its FRN and need its status, sectors, permission categories or the `firm_id` that get_firm takes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/search-firms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "122702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_unauthorised` | boolean | No | Also list unauthorised firms, clones and scam warnings the register hides by default (default false) |
| `page` | number | No | 1-based page; the response's `next_page` is the continuation |
| `page_size` | number | No | Rows per page (default 20) |
| `query` | string | Yes | Firm name or firm reference number (FRN), e.g. `Barclays` or `122702` |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "include_unauthorised": false,
  "next_page": null,
  "observed_at_ms": 1797196985560,
  "page": 1,
  "page_size": 20,
  "query": "122702",
  "results": [
    {
      "firm_id": "001b000000MfF1EAAV",
      "frn": "122702",
      "name": "Barclays Bank Plc",
      "permission_categories": [
        "CBTL"
      ],
      "postcode": "E14 5HP",
      "register_status": "Authorised",
      "sectors": [
        "Investment"
      ],
      "source_url": "https://register.fca.org.uk/s/firm?id=001b000000MfF1EAAV",
      "status": "Authorised",
      "sub_status": null,
      "town": "London",
      "trading_names": [
        "Barclays Investment Bank"
      ]
    }
  ],
  "total": 1
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/search-firms.json`](../../../catalog/models/fca-register/search-firms.json) · Store page: https://www.sandbase.ai/model/fca-register/search-firms
