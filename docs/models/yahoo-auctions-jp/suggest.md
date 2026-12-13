# Yahoo Auctions Japan Suggest API: pricing, parameters and code examples

`yahoo-auctions-jp/suggest` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before search when the exact Japanese term is unknown; an unknown prefix legitimately returns no keywords.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/suggest", "query": "nikon f3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-auctions-jp/suggest', {'query': 'nikon f3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("yahoo-auctions-jp/suggest", {
  "query": "nikon f3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "yahoo-auctions-jp/suggest", sandbase.Params{
	"query": "nikon f3",
})
```

Same call via the path form: `POST /v1/api/yahoo-auctions-jp/suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Query.  |

## Details

Keyword completions Yahoo! Auctions offers for a search prefix (Japanese or Latin text).

### When to use

Before search when the exact Japanese term is unknown; an unknown prefix legitimately returns no keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "nikon f3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [],
  "count": 10,
  "keywords": [
    "nikon f3p"
  ],
  "observed_at_ms": 1797167730577,
  "query": "nikon f3"
}
```

### Notes

- Data comes from Yahoo Auctions Japan through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/suggest.json`](../../../catalog/models/yahoo-auctions-jp/suggest.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/suggest
