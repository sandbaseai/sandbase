# WIPO Brand Database Get Database Stats API: pricing, parameters and code examples

`wipo/get-database-stats` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

For the size of the database and the distribution of records by office or country.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/get-database-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wipo/get-database-stats', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wipo/get-database-stats", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wipo/get-database-stats", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/wipo/get-database-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Buckets kept per facet, largest first.  |

## Details

Database-wide counts (GET /dbinfo): total records and the top buckets by designated territory, IP office and applicant country.

### When to use

For the size of the database and the distribution of records by office or country.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/get-database-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Buckets kept per facet, largest first. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "applicant_country_code": {
    "bucket_count": 371,
    "buckets": [
      {
        "count": 14313740,
        "value": "US"
      }
    ]
  },
  "designation": {
    "bucket_count": 142,
    "buckets": [
      {
        "count": 13315713,
        "value": "US"
      }
    ]
  },
  "observed_at_ms": 1791012775390,
  "office": {
    "bucket_count": 89,
    "buckets": [
      {
        "count": 12909599,
        "value": "US"
      }
    ]
  },
  "total_records": 76891139
}
```

### Notes

- Data comes from WIPO Brand Database through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/get-database-stats.json`](../../../catalog/models/wipo/get-database-stats.json) · Store page: https://www.sandbase.ai/model/wipo/get-database-stats
