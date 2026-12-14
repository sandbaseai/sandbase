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

This API searches CME Group's product catalog across all trading venues using contract names or trading codes. It returns paginated product listings containing numeric product IDs, clearing codes, exchange affiliations, and recent trading volume and open interest metrics. Use this endpoint to look up product identifiers required by other CME Group market data endpoints.

### Use cases

- Find the numeric product ID for a specific futures contract before requesting quotes or historical settlement prices.
- Map Globex ticker symbols and clearing codes to standardized CME product metadata.
- Search for available instruments within specific asset groups, such as interest rates or agricultural commodities.
- Screen for actively traded contracts by checking reported volume and open interest values.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of product records returned in the current response page. |
| `page` | The current page number of the paginated result set. |
| `page_total` | The total number of result pages available for the given query. |
| `products[].product_id` | The unique CME numeric identifier for the product, used as an input parameter in downstream endpoints. |
| `products[].name` | The full descriptive name of the futures or options product. |
| `products[].globex_code` | The trading symbol used for the contract on the CME Globex electronic trading platform. |
| `products[].clearing_code` | The identifier assigned to the contract for post-trade clearing and settlement processing. |
| `products[].exchange` | The specific CME Group exchange where the product is listed, such as CME or CBOT. |
| `products[].volume` | The total number of contracts traded during the observed trading session. |
| `products[].open_interest` | The total count of outstanding, unsettled derivative contracts active at the time of observation. |

### Notes

- Pagination is controlled using the `page` and `page_size` request parameters; navigate subsequent results using `next_page`.
- Search strings submitted via `query` match against both full product names and ticker symbols such as 'ZQ' or 'fed funds'.
- Obtain `product_id` values from this endpoint to query [cme-group/futures-quotes](/apis/cme-group/futures-quotes) or [cme-group/contract-specs](/apis/cme-group/contract-specs).
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/product-search.json`](../../../catalog/models/cme-group/product-search.json) · Store page: https://www.sandbase.ai/model/cme-group/product-search
