# Best Buy Suggestions API: pricing, parameters and code examples

`bestbuy/suggestions` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get autocomplete suggestions for a search prefix.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/suggestions", "query": "iphone 16"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/suggestions', {'query': 'iphone 16'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/suggestions", {
  "query": "iphone 16"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/suggestions", sandbase.Params{
	"query": "iphone 16",
})
```

Same call via the path form: `POST /v1/api/bestbuy/suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | number |  | Count.  |
| `query` | string | yes | Query.  |

## Details

The Best Buy Suggestions API returns search autocomplete suggestions and associated product SKUs based on a search prefix. It requires a text query string and optionally accepts a count parameter to control the number of suggestions returned.

### Use cases

- Populate real-time autocomplete dropdowns in retail search interfaces.
- Identify top-associated product SKUs before a full search is executed.
- Detect query corrections for misspelled or incomplete product names.
- Prefetch item listings by passing suggested SKUs to [bestbuy/product](/apis/bestbuy/product).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone 16"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "corrected_query": null,
  "count": 10,
  "country": "US",
  "observed_at_ms": 1797150528125,
  "query": "iphone 16",
  "suggestions": [
    {
      "skus": [
        "6507522"
      ],
      "text": "iphone 16"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `corrected_query` | The spelling-corrected search term if an error was detected, otherwise null. |
| `count` | The maximum number of suggestion entries requested or returned. |
| `country` | The two-letter ISO country code associated with the results, such as US. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the suggestion response was generated. |
| `query` | The search prefix string submitted in the request. |
| `suggestions[]` | A list of suggestion objects matching the query prefix. |
| `suggestions[].text` | The completed search term suggested for the user query. |
| `suggestions[].skus[]` | An array of product SKU identifiers associated with the suggested search phrase. |

### Notes

- The request body requires a `query` string, while the `count` integer is optional.
- Returned SKUs from `suggestions[].skus` can be directly looked up using [bestbuy/product](/apis/bestbuy/product).
- To retrieve full catalog results for a completed suggestion string, submit the `text` value to [bestbuy/search](/apis/bestbuy/search).
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/suggestions.json`](../../../catalog/models/bestbuy/suggestions.json) · Store page: https://www.sandbase.ai/model/bestbuy/suggestions
