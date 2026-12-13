# Forex Factory Search Events API: pricing, parameters and code examples

`forexfactory/search-events` · data API · Forex Factory · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find an indicator series (e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forexfactory/search-events", "query": "cpi"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('forexfactory/search-events', {'query': 'cpi'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("forexfactory/search-events", {
  "query": "cpi"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "forexfactory/search-events", sandbase.Params{
	"query": "cpi",
})
```

Same call via the path form: `POST /v1/api/forexfactory/search-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Indicator name fragment, e.g. `cpi`, `nonfarm`, `rate decision`.  |

## Details

Search calendar indicators by name (the calendar's autocomplete). Returns matching indicator series with their ebase_id, slug, impact and solo page URL.

### When to use

To find an indicator series (e.g. `cpi`, `nonfarm`) before listing its releases; the result has no per-release event_id, use list_events for those.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/forexfactory/search-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "cpi"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Indicator name fragment, e.g. `cpi`, `nonfarm`, `rate decision`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797167825693,
  "query": "cpi",
  "result_count": 15,
  "results": [
    {
      "ebase_id": 79,
      "impact": "high",
      "name": "US Core CPI m/m",
      "slug": "us-core-cpi-mm",
      "solo_url": "https://www.forexfactory.com/calendar/79-us-core-cpi-mm"
    }
  ],
  "source_url": "https://www.forexfactory.com/calendar/search?solo=1&q=cpi"
}
```

### Notes

- Data comes from Forex Factory through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/forexfactory/search-events.json`](../../../catalog/models/forexfactory/search-events.json) · Store page: https://www.sandbase.ai/model/forexfactory/search-events
