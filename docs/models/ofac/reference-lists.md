# OFAC Sanctions Reference Lists API: pricing, parameters and code examples

`ofac/reference-lists` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before filtering by program, or to map a program code or list name seen in a record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/reference-lists"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/reference-lists', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ofac/reference-lists", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ofac/reference-lists", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ofac/reference-lists` with the body above minus `model`.

## Details

This API returns the complete set of reference vocabularies used in OFAC sanctions data, including all active sanctions program codes and official list names. It requires no query parameters or request body. Use it to discover valid filter values before querying or to interpret code abbreviations returned in sanctions records.

### Use cases

- Populating user interface dropdowns for filtering sanctions searches by specific programs.
- Validating program code inputs before submitting requests to sanctions search endpoints.
- Decoding sanctions program abbreviations displayed on entity detail views.
- Checking whether a specific list name or program code is currently recognized by OFAC.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/reference-lists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "lists": [
    "SDN List"
  ],
  "observed_at_ms": 1797196990464,
  "programs": [
    "CUBA"
  ],
  "source_url": "https://sanctionslistservice.ofac.treas.gov/sanctions-programs"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `lists` | List of all official OFAC sanctions list names. |
| `lists[]` | An individual sanctions list name, such as "SDN List" or "FSE List". |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the reference data was recorded. |
| `programs` | List of all active sanctions program code identifiers. |
| `programs[]` | An individual sanctions program code string, such as "CUBA" or "FTO". |
| `source_url` | The official source URL where OFAC publishes the sanctions programs reference list. |

### Notes

- This endpoint accepts no request parameters and returns the entire reference vocabulary in a single payload without pagination.
- The values in `programs` can be passed to the filter parameters of [ofac/search](/apis/ofac/search) or matched against program codes returned by [ofac/record](/apis/ofac/record).
- Both `lists` and `programs` contain distinct string identifiers and are not sorted in a guaranteed order.
- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/reference-lists.json`](../../../catalog/models/ofac/reference-lists.json) · Store page: https://www.sandbase.ai/model/ofac/reference-lists
