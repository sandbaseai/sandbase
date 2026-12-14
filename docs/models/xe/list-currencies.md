# XE Currency List Currencies API: pricing, parameters and code examples

`xe/list-currencies` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover valid codes and slugs before calling the other functions.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/list-currencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/list-currencies', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/list-currencies", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/list-currencies", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/xe/list-currencies` with the body above minus `model`.

## Details

This endpoint returns the full list of currencies tracked in XE's index, covering national fiat currencies, precious metals, and cryptocurrencies. Each entry includes its currency code, profile slug, alphabetical group, and XE popularity ranking, alongside a shortlist of top currencies. The endpoint accepts no request parameters.

### Use cases

- Populate currency selection dropdowns and pickers in user interfaces.
- Look up valid currency slugs required to query [xe/currency-profile](/apis/xe/currency-profile).
- Sort currencies by global popularity rank to show commonly traded currencies first.
- Validate currency codes before querying conversion endpoints like [xe/convert](/apis/xe/convert).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/list-currencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 180,
  "currencies": [
    {
      "code": "ADA",
      "group": "A",
      "popularity": 172,
      "slug": "ada-cardano"
    }
  ],
  "observed_at_ms": 1797197075821,
  "popular": [
    "USD"
  ],
  "source_url": "https://www.xe.com/en-us/currency/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of currency entries returned in the currencies array. |
| `currencies[].code` | Standard currency identifier, such as a three-letter ISO currency code or cryptocurrency ticker. |
| `currencies[].group` | Alphabetical index grouping letter for the currency based on its code. |
| `currencies[].popularity` | Integer popularity rank assigned by XE, where 1 indicates the most popular currency. |
| `currencies[].slug` | URL-friendly string identifier used to access encyclopedia data for the currency. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the index data was observed. |
| `popular[]` | Array of currency codes highlighting XE's most frequently referenced currencies in ranked order. |
| `source_url` | Canonical web URL for XE's currency directory page. |

### Notes

- The endpoint requires an empty request body and returns all available currencies in a single response without pagination.
- Items in the `currencies` array are pre-sorted alphabetically by `code`.
- Use the `slug` field as the identifier parameter when requesting detailed profile information from [xe/currency-profile](/apis/xe/currency-profile).
- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/list-currencies.json`](../../../catalog/models/xe/list-currencies.json) · Store page: https://www.sandbase.ai/model/xe/list-currencies
