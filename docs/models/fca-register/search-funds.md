# FCA Register Search Funds API: pricing, parameters and code examples

`fca-register/search-funds` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know (part of) a fund or umbrella name or a PRN and need its status, structure or the `fund_id` that get_fund takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/search-funds", "query": "122702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/search-funds', {'query': '122702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/search-funds", {
  "query": "122702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/search-funds", sandbase.Params{
	"query": "122702",
})
```

Same call via the path form: `POST /v1/api/fca-register/search-funds` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of the client-side slice  |
| `query` | string | yes | Fund name or product reference number (PRN); matched case-insensitively  |
| `page_size` | number |  | Rows per page (default 20)  |

## Details

This API searches the UK Financial Conduct Authority (FCA) Register for collective investment schemes and funds using a name or Product Reference Number (PRN). It returns a paginated list of matching fund records along with total hit counts. Requests require a search query string and accept optional pagination parameters.

### Use cases

- Verify whether a marketed collective investment scheme holds active authorization on the FCA Register.
- Resolve a fund name or Product Reference Number to its identifier for detailed lookup in fca-register/get-fund.
- Search for umbrella fund structures and sub-funds matching a given name keyword.
- Audit fund product references against official regulatory registration records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/search-funds" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "122702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page of the client-side slice |
| `page_size` | number | No | Rows per page (default 20) |
| `query` | string | Yes | Fund name or product reference number (PRN); matched case-insensitively |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 0,
  "next_page": null,
  "observed_at_ms": 1797196986364,
  "page": 1,
  "page_size": 20,
  "query": "122702",
  "results": [],
  "total": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of fund records returned in the current response slice. |
| `next_page` | The index number of the subsequent page, or null if no further pages exist. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds recording when the register response was captured. |
| `page` | The 1-based index of the current page slice. |
| `page_size` | The maximum number of fund rows configured for the response page. |
| `query` | The raw search string or Product Reference Number submitted in the request. |
| `results` | An array containing matching fund and collective investment scheme records. |
| `total` | The total number of funds matching the search criteria across all pages. |

### Notes

- The query parameter matches fund names and Product Reference Numbers (PRNs) case-insensitively.
- Searches with no matching register records return an HTTP 200 response with a total of 0 and an empty results array.
- Pagination uses 1-based indexing for page and defaults to 20 records per slice via page_size.
- Use the fund identifiers found in search results to retrieve detailed fund information via [fca-register/get-fund](/apis/fca-register/get-fund).
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/search-funds.json`](../../../catalog/models/fca-register/search-funds.json) · Store page: https://www.sandbase.ai/model/fca-register/search-funds
