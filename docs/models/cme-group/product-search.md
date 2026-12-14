# CME Group Product Search API: pricing, parameters and code examples

`cme-group/product-search` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find the product_id for futures_quotes, futures_settlements, futures_volume and contract_specs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/product-search", "query": "fed funds"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/product-search', {'query': 'fed funds'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/product-search", {
  "query": "fed funds"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/product-search", sandbase.Params{
	"query": "fed funds",
})
```

Same call via the path form: `POST /v1/api/cme-group/product-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Name or code substring, e.g. 'fed funds', 'sofr', 'ZQ'.  |
| `page_size` | number |  | Page size.  |

## Details

Search CME's product slate (futures, all venues) by name or code and get numeric product ids with Globex/clearing codes, group, exchange, volume and open interest, ranked by CME's rank; paged with page / page_size.

### When to use

Start here to find the product_id for futures_quotes, futures_settlements, futures_volume and contract_specs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/product-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "fed funds"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page. |
| `page_size` | number | No | Page size. |
| `query` | string | Yes | Name or code substring, e.g. 'fed funds', 'sofr', 'ZQ'. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "next_page": 2,
  "observed_at_ms": 1797196877169,
  "page": 1,
  "page_total": 115,
  "products": [
    {
      "cleared_as": "Futures",
      "clearing_code": "FFV",
      "exchange": "CME",
      "globex_code": "FFV",
      "group": "Interest Rate",
      "name": "Fed Funds Variation Futures",
      "open_interest": 0,
      "product_id": 10743,
      "sub_group": "Stirs",
      "url": "https://www.cmegroup.com/markets/interest-rates/stirs/fed-funds-variation_contract_specifications.html",
      "venues": "Globex ClearPort",
      "volume": 0
    }
  ],
  "query": "fed funds"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/product-search.json`](../../../catalog/models/cme-group/product-search.json) · Store page: https://www.sandbase.ai/model/cme-group/product-search
