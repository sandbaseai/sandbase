# Delaware Corporations Search API: pricing, parameters and code examples

`delaware-corps/search` · data API · Delaware Division of Corporations · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know an entity name or a Delaware file number and need the matching registrations and their file numbers; follow up with `entity` for the free details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "delaware-corps/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('delaware-corps/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("delaware-corps/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "delaware-corps/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/delaware-corps/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string |  | Entity name or name fragment. Wrap the whole name in double quotes for the site's exact-name search. Exactly one of `name` or `file_number`.  |
| `file_number` | string |  | Delaware file number (digits only, e.g. 6872331). Exactly one of `name` or `file_number`. Pattern: ^[0-9]{1,10}$.  |

## Details

This API searches the Delaware entity registry and returns matching entity names and their assigned file numbers. Requests require exactly one parameter: an entity name string or a numeric Delaware file number. Responses return up to 50 matching records without corporate legal status.

### Use cases

- Find the official Delaware file number associated with a known company name or substring.
- Confirm the exact legal name of a Delaware entity using its file number.
- Check for existing entity names before filing a new business registration in Delaware.
- Obtain entity file numbers to use as input for retrieving full corporate records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/delaware-corps/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "sideguide"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `file_number` | string | No | Delaware file number (digits only, e.g. 6872331). Exactly one of `name` or `file_number`. Pattern: ^[0-9]{1,10}$. |
| `name` | string | No | Entity name or name fragment. Wrap the whole name in double quotes for the site's exact-name search. Exactly one of `name` or `file_number`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "entities": [
    {
      "details_available": true,
      "file_number": "5271344",
      "name": "SIDEGUIDE INC."
    }
  ],
  "notice": null,
  "observed_at_ms": 1797263161037,
  "query": {
    "file_number": null,
    "name": "sideguide"
  },
  "source": "https://icis.corp.delaware.gov/ecorp/entitysearch/NameSearch.aspx",
  "status_included": false,
  "truncated": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of entity records returned in the current response. |
| `entities[]` | The array of matching Delaware entity search results. |
| `entities[].details_available` | Boolean indicating whether detailed entity records can be fetched for this registration. |
| `entities[].file_number` | The unique numeric filing identifier assigned to the entity by Delaware. |
| `entities[].name` | The registered legal name of the entity. |
| `notice` | Informational message or system notice returned by the registry, or null if empty. |
| `observed_at_ms` | Timestamp of the registry query in Unix milliseconds. |
| `truncated` | Boolean set to true if the search matched more than the 50-record limit imposed by the registry. |

### Notes

- Provide exactly one lookup parameter: `name` (case-insensitive substring; wrap in double quotes for exact match) or `file_number` (1 to 10 digits).
- Results are capped at 50 records without pagination; queries returning 50 records set `truncated` to true.
- Search results omit legal status; pass the returned `file_number` to [delaware-corps/entity](/apis/delaware-corps/entity) to retrieve entity details.
- Data comes from Delaware Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/delaware-corps/search.json`](../../../catalog/models/delaware-corps/search.json) · Store page: https://www.sandbase.ai/model/delaware-corps/search
