# FCA Register Search Individuals API: pricing, parameters and code examples

`fca-register/search-individuals` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know an individual's name (or IRN) and need their status, roles, the firms they are approved at or the `individual_id` that get_individual takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/search-individuals", "query": "122702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/search-individuals', {'query': '122702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/search-individuals", {
  "query": "122702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/search-individuals", sandbase.Params{
	"query": "122702",
})
```

Same call via the path form: `POST /v1/api/fca-register/search-individuals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; the response's `next_page` is the continuation  |
| `query` | string | yes | Individual name (words are matched separately) or IRN  |
| `page_size` | number |  | Rows per page (default 20)  |

## Details

The FCA Register Search Individuals API searches approved individuals and directory persons on the UK Financial Conduct Authority register by name or Individual Reference Number (IRN). It returns matching individuals alongside their associated firms and controlled functions. Requests require a query string and support optional pagination parameters.

### Use cases

- Look up an individual's unique identifier to query their full record via [fca-register/get-individual](/apis/fca-register/get-individual).
- Verify the controlled functions and active roles an individual holds at authorized firms.
- Search for individuals across the FCA register using their Individual Reference Number (IRN).
- Check whether an individual appears as an approved person or directory person under FCA regulation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/search-individuals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "122702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page; the response's `next_page` is the continuation |
| `page_size` | number | No | Rows per page (default 20) |
| `query` | string | Yes | Individual name (words are matched separately) or IRN |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 0,
  "next_page": null,
  "observed_at_ms": 1797196985891,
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
| `count` | The number of individual records returned in the current page. |
| `next_page` | The 1-based index of the subsequent page of results, or null if there are no more pages. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the register search was performed. |
| `page` | The 1-based index of the current results page. |
| `page_size` | The maximum number of records requested per page (defaults to 20). |
| `query` | The search term submitted in the request, matched against individual names or IRNs. |
| `results` | The list of matching individual records containing their identifiers, roles, and linked firms. |
| `total` | The total number of matching records found across all pages. |

### Notes

- The `query` parameter accepts an Individual Reference Number (IRN) or a name, with multi-word names split on whitespace to match terms separately.
- Pagination is 1-based; when additional results exist, pass the integer from `next_page` into the `page` parameter of your next request.
- Searches that yield no matches return a standard 200 response with `total` set to 0 and `results` as an empty array.
- Use the identifier retrieved from `results` to fetch detailed profiles with [fca-register/get-individual](/apis/fca-register/get-individual).
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/search-individuals.json`](../../../catalog/models/fca-register/search-individuals.json) · Store page: https://www.sandbase.ai/model/fca-register/search-individuals
