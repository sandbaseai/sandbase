# WIPO Brand Database Get Coverage API: pricing, parameters and code examples

`wipo/get-coverage` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To list the office codes accepted by search_trademarks and see how fresh each collection is.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/get-coverage"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wipo/get-coverage', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wipo/get-coverage", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wipo/get-coverage", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/wipo/get-coverage` with the body above minus `model`.

## Details

Per-office coverage of the database (GET /coverage): record count, earliest record date, latest record date and last update date for each of the IP offices WIPO loads.

### When to use

To list the office codes accepted by search_trademarks and see how fresh each collection is.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/get-coverage" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1791012761749,
  "office_count": 89,
  "offices": [
    {
      "earliest": "1993-02-06",
      "latest": "2026-09-25",
      "office": "AE",
      "records": 328532,
      "updated": "2026-10-01"
    }
  ],
  "total_records": 76891139
}
```

### Notes

- Data comes from WIPO Brand Database through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/get-coverage.json`](../../../catalog/models/wipo/get-coverage.json) · Store page: https://www.sandbase.ai/model/wipo/get-coverage
