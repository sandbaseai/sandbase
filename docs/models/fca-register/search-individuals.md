# FCA Register Search Individuals API: pricing, parameters and code examples

`fca-register/search-individuals` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know an individual's name (or IRN) and need their status, roles, the firms they are approved at or the `individual_id` that get_individual takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/search-individuals", "query": "122702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/search-individuals', {'query': '122702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/search-individuals", {
  "query": "122702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/search-individuals", sandbase.Params{
	"query": "122702",
})
```

Same call via the path form: `POST /v1/api/fca-register/search-individuals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; the response's `next_page` is the continuation  |
| `query` | string | yes | Individual name (words are matched separately) or IRN  |
| `page_size` | number |  | Rows per page (default 20)  |

## Details

Search approved individuals and directory persons (ShPo_LEX_Reg_SearchController.getContactIds) by name, one server page at a time (default 20 rows); the name is split on whitespace like the register's own search box. Each hit lists the individual's controlled functions with the firm they are held at. No match is a successful empty page (total 0).

### When to use

You know an individual's name (or IRN) and need their status, roles, the firms they are approved at or the `individual_id` that get_individual takes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/search-individuals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "122702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page; the response's `next_page` is the continuation |
| `page_size` | number | No | Rows per page (default 20) |
| `query` | string | Yes | Individual name (words are matched separately) or IRN |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 0,
  "next_page": null,
  "observed_at_ms": 1797196985891,
  "page": 1,
  "page_size": 20,
  "query": "122702",
  "results": [],
  "total": 0
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/search-individuals.json`](../../../catalog/models/fca-register/search-individuals.json) · Store page: https://www.sandbase.ai/model/fca-register/search-individuals
