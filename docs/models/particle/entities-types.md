# Particle Entities Types API: pricing, parameters and code examples

`particle/entities-types` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to see what the type filter on entities/list can take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/entities-types"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/entities-types', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/entities-types", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/entities-types", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/entities-types` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

The Particle Entities Types API returns a list of supported entity categories, including their display names and URL-safe slugs. It accepts optional pagination parameters, including a limit and a cursor. When the limit parameter is omitted, it returns the entire list of entity types.

### Use cases

- Populate dropdown menus for entity category filtering in search interfaces.
- Validate category slugs before passing them to entity filtering endpoints.
- Retrieve valid entity type slugs to filter episode search queries.
- Map category slugs back to human-readable names in analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/entities-types" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "name": "Administrative Area",
      "slug": "administrative-area"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | List of available entity category objects. |
| `data[].name` | Human-readable display name of the entity category, such as 'Administrative Area' or 'Airline'. |
| `data[].slug` | Kebab-case slug identifying the entity category, used as a filter value in related endpoints. |
| `has_more` | Boolean flag indicating whether more pages of entity categories are available. |

### Notes

- Omit the `limit` parameter to retrieve all entity categories in a single request.
- Pagination is handled via an opaque `cursor` string; pass the cursor from the previous response along with identical filter options to fetch subsequent pages.
- The returned `slug` values can be used to filter entities in [particle/entities-list](/apis/particle/entities-list) or to filter episodes in [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/entities-types.json`](../../../catalog/models/particle/entities-types.json) · Store page: https://www.sandbase.ai/model/particle/entities-types
