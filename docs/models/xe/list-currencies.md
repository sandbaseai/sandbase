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

Every currency in XE's encyclopedia index (about 180 ISO currencies, metals and crypto): code, encyclopedia slug (the `currency_profile` identifier), XE's popularity rank and the index group, sorted by code; plus XE's `popular` shortlist in its order.

### When to use

Discover valid codes and slugs before calling the other functions.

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

### Notes

- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/list-currencies.json`](../../../catalog/models/xe/list-currencies.json) · Store page: https://www.sandbase.ai/model/xe/list-currencies
