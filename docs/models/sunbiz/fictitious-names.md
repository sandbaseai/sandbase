# Florida Sunbiz Fictitious Names API: pricing, parameters and code examples

`sunbiz/fictitious-names` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find a Florida trade name / DBA and the registration number behind it; then call fictitious_name for the owner entity.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/fictitious-names", "query": "Priority One Signs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/fictitious-names', {'query': 'Priority One Signs'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sunbiz/fictitious-names", {
  "query": "Priority One Signs"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sunbiz/fictitious-names", sandbase.Params{
	"query": "Priority One Signs",
})
```

Same call via the path form: `POST /v1/api/sunbiz/fictitious-names` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Fictitious name to start the alphabetical list at.  |
| `cursor` | string |  | Unmodified next_cursor or previous_cursor from a preceding response; keep the same query.  |

## Details

This API browses the alphabetical Florida fictitious name (DBA) index, starting at the name nearest to the search term. It accepts a required starting query and an optional pagination cursor. Each returned record includes the business name, address, filing status, and registration number.

### Use cases

- Look up a Florida DBA registration number to query owner entity details.
- Inspect alphabetical neighbors of a business name to check for similar existing trade names.
- Verify the active or expired status of a known Florida fictitious business name.
- Paginate through sequential Florida DBA records to track new or historical name filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/fictitious-names" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Priority One Signs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Unmodified next_cursor or previous_cursor from a preceding response; keep the same query. |
| `query` | string | Yes | Fictitious name to start the alphabetical list at. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "list_title": "Fictitious Name List",
  "next_cursor": "https://dos.sunbiz.org/scripts/ficregl.exe?action=REGNXT&docnum=G16000061135",
  "observed_at_ms": 1797168210414,
  "previous_cursor": "https://dos.sunbiz.org/scripts/ficregl.exe?action=REGPRE&docnum=G20000029235",
  "query": "Priority One Signs",
  "records": [
    {
      "address": "174 GLADES RD",
      "city": "BOCA RATON",
      "county": "PALM BEACH",
      "name": "PRIORITY ONE SIGNS",
      "registration_number": "G20000029235",
      "source_url": "https://dos.sunbiz.org/scripts/ficidet.exe?action=DETREG&docnum=G20000029235&rdocnum=G20000029235",
      "state": "FL",
      "status": "E"
    }
  ],
  "scope": "One source-ordered page (20 rows) of the alphabetical Florida fictitious name list starting at the nearest name; neighbours are included and an unmatched que...",
  "source_url": "https://dos.sunbiz.org/scripts/ficregl.exe"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].name` | The registered fictitious business or DBA name. |
| `records[].registration_number` | The unique Florida state registration number for the fictitious name (for example, 'G20000029235'). |
| `records[].status` | Single-letter filing status code, such as 'A' for active or 'E' for expired. |
| `records[].address` | Street address filed for the fictitious business name. |
| `records[].city` | City associated with the registration address. |
| `records[].county` | County where the fictitious name is registered, or 'MULTIPLE'. |
| `next_cursor` | Pagination string to pass into the cursor parameter to fetch the next 20 alphabetical records. |
| `previous_cursor` | Pagination string to pass into the cursor parameter to fetch the preceding 20 alphabetical records. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds recording when the registry list was retrieved. |

### Notes

- Queries do not filter for exact matches; the response returns 20 alphabetical entries starting at or near your query even if no exact match exists.
- For pagination, pass the unmodified `next_cursor` or `previous_cursor` value into `cursor` while retaining the original `query` parameter.
- Use the returned `registration_number` with [sunbiz/fictitious-name](/apis/sunbiz/fictitious-name) to retrieve the underlying owner entity, or use [sunbiz/search](/apis/sunbiz/search) to search standard corporate entity names.
- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/fictitious-names.json`](../../../catalog/models/sunbiz/fictitious-names.json) · Store page: https://www.sandbase.ai/model/sunbiz/fictitious-names
