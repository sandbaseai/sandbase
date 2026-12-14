# Fiscal.ai Ownership Holders List API: pricing, parameters and code examples

`fiscal-ai/ownership-holders-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Call to resolve an institution's name to the holder id that ownership/holder-holdings needs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ownership-holders-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ownership-holders-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ownership-holders-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ownership-holders-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ownership-holders-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

The Ownership Holders List endpoint provides a paginated directory of institutional holders, returning their names, unique holder identifiers, and SEC Central Index Key (CIK) values. It takes optional pagination parameters and does not require a company identifier.

### Use cases

- Resolve an institutional investor name to a holder ID before querying portfolio holdings.
- Map an institution's SEC CIK code to its internal API holder identifier.
- Ingest and maintain a local reference directory of institutional investment entities.
- Locate a specific institution's ID for follow-up ownership analytics and tracking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-holders-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "cik": "1543151",
      "holderId": "a15339b7-a74d-4af6-a902-0783cc229184",
      "holderName": "Uber Technologies, Inc"
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 15052,
    "totalPages": 61
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].cik` | The SEC Central Index Key (CIK) string assigned to the institution. |
| `data[].holderId` | The unique UUID identifier representing the institutional holder. |
| `data[].holderName` | The legal or reported name of the institutional entity. |
| `pagination.hasNextPage` | Boolean flag indicating whether another page of results exists. |
| `pagination.hasPreviousPage` | Boolean flag indicating whether an earlier page of results exists. |
| `pagination.page` | The current page number of results returned, using 1-based indexing. |
| `pagination.pageSize` | The maximum number of institutional holders returned per page. |
| `pagination.totalCount` | The total number of institutional holders matching the query across all pages. |
| `pagination.totalPages` | The total number of pages available at the selected page size. |

### Notes

- Pagination is 1-indexed via `pageNumber`, with `pageSize` supporting up to 250 records per page.
- The retrieved `holderId` UUID can be supplied to [fiscal-ai/ownership-holder-holdings](/apis/fiscal-ai/ownership-holder-holdings) to inspect individual institutional portfolios.
- You can pass an empty JSON body `{}` to retrieve the default first page of 250 records.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-holders-list.json`](../../../catalog/models/fiscal-ai/ownership-holders-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-holders-list
