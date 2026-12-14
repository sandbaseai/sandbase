# Benzinga Calendar Ratings Firms API: pricing, parameters and code examples

`benzinga/calendar-ratings-firms` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Use to enumerate the covering firms or to turn a firm name into the id that calendar/ratings filters on as parameters[firm_id].

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-ratings-firms"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-ratings-firms', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/calendar-ratings-firms", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/calendar-ratings-firms", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/calendar-ratings-firms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `firm` | string |  | Firm identifier to look up. Set this when you already hold a firm_id from a ratings record and want the firm's details.  |
| `page` | number |  | Page offset, limited to 0-100000. Set this only when paging past the first block of firms.  |
| `fields` | string |  | Comma-separated list of response fields to return. Set it when you only need id and name.  |
| `updated` | number |  | Unix timestamp (UTC); only firms updated at or after this are returned. Set this to poll for newly added or renamed firms since your last sync.  |
| `pageSize` | number |  | Number of firms to return, limit 1000. Raise it to pull the whole firm list in one call.  |

## Details

The research firms that post analyst ratings. The sample payload carries only id and name per firm; the reference additionally documents currency, homepage and updated.

### When to use

Use to enumerate the covering firms or to turn a firm name into the id that calendar/ratings filters on as parameters[firm_id]. For an individual analyst and their track record use calendar/ratings-analysts; for the ratings themselves use calendar/ratings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-ratings-firms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset, limited to 0-100000. Set this only when paging past the first block of firms. |
| `pageSize` | number | No | Number of firms to return, limit 1000. Raise it to pull the whole firm list in one call. |
| `fields` | string | No | Comma-separated list of response fields to return. Set it when you only need id and name. |
| `firm` | string | No | Firm identifier to look up. Set this when you already hold a firm_id from a ratings record and want the firm's details. |
| `updated` | number | No | Unix timestamp (UTC); only firms updated at or after this are returned. Set this to poll for newly added or renamed firms since your last sync. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "analyst_ratings_firm": [
    {
      "id": "<id>",
      "name": "<name>",
      "currency": "<currency>",
      "homepage": "<homepage>",
      "updated": 0
    }
  ]
}
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-ratings-firms.json`](../../../catalog/models/benzinga/calendar-ratings-firms.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-ratings-firms
