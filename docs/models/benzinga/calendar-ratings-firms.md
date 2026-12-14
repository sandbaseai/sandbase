# Benzinga Calendar Ratings Firms API: pricing, parameters and code examples

`benzinga/calendar-ratings-firms` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Use to enumerate the covering firms or to turn a firm name into the id that calendar/ratings filters on as parameters[firm_id].

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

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

This API returns a directory of research firms that issue analyst ratings, providing unique identifiers and firm names. Requests require no mandatory parameters, but callers can filter by firm identifier, query records modified after a given Unix timestamp, or request specific fields.

### Use cases

- Look up a research firm's unique identifier by name to use as a filter in ratings endpoints.
- Poll for newly added or renamed analyst firms since a prior sync timestamp.
- Populate firm selection dropdowns and autocomplete menus in equity research tools.
- Retrieve the canonical name and details of a research firm using an existing firm identifier.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "analyst_ratings_firm": [
    {
      "id": "6ae434f938f31cbf68ffa25b",
      "name": "Z2 Capital, LLC"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `analyst_ratings_firm` | Array of research firm records matching the query parameters. |
| `analyst_ratings_firm[].id` | Unique alphanumeric identifier for the research firm. |
| `analyst_ratings_firm[].name` | Full legal or commercial name of the research firm. |

### Notes

- Pagination is controlled by `page` (0 to 100000) and `pageSize` (up to 1000 records per request).
- Filter for incremental updates by providing a UTC Unix timestamp in the `updated` query parameter.
- Use the returned firm `id` to filter historical and upcoming ratings via [benzinga/calendar-ratings](/apis/benzinga/calendar-ratings).
- To view individual analyst profiles and their specific coverage track records, call [benzinga/calendar-ratings-analysts](/apis/benzinga/calendar-ratings-analysts).
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-ratings-firms.json`](../../../catalog/models/benzinga/calendar-ratings-firms.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-ratings-firms
