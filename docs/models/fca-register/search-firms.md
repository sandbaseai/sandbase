# FCA Register Search Firms API: pricing, parameters and code examples

`fca-register/search-firms` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know (part of) a firm's name or its FRN and need its status, sectors, permission categories or the `firm_id` that get_firm takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/search-firms", "query": "122702"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/search-firms', {'query': '122702'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/search-firms", {
  "query": "122702"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/search-firms", sandbase.Params{
	"query": "122702",
})
```

Same call via the path form: `POST /v1/api/fca-register/search-firms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; the response's `next_page` is the continuation  |
| `query` | string | yes | Firm name or firm reference number (FRN), e.g. `Barclays` or `122702`  |
| `page_size` | number |  | Rows per page (default 20)  |
| `include_unauthorised` | boolean |  | Also list unauthorised firms, clones and scam warnings the register hides by default (default false)  |

## Details

This API searches the UK Financial Conduct Authority (FCA) Register for firms using a company name or Firm Reference Number (FRN). It returns a paginated list of matching entities, including their authorisation status, permission categories, location details, and internal register IDs. You must provide a query string, with optional parameters to control pagination and whether to include unauthorised or clone firms.

### Use cases

- Verify whether a UK financial institution is actively authorised before initiating a business partnership.
- Look up a firm by its Firm Reference Number (FRN) to obtain the firm_id required for deeper queries.
- Screen potential financial service providers against FCA scam warnings and unauthorized clone lists.
- Identify the specific permission categories and market sectors a firm is regulated to operate within.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/search-firms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "122702"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_unauthorised` | boolean | No | Also list unauthorised firms, clones and scam warnings the register hides by default (default false) |
| `page` | number | No | 1-based page; the response's `next_page` is the continuation |
| `page_size` | number | No | Rows per page (default 20) |
| `query` | string | Yes | Firm name or firm reference number (FRN), e.g. `Barclays` or `122702` |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "include_unauthorised": false,
  "next_page": null,
  "observed_at_ms": 1797196985560,
  "page": 1,
  "page_size": 20,
  "query": "122702",
  "results": [
    {
      "firm_id": "001b000000MfF1EAAV",
      "frn": "122702",
      "name": "Barclays Bank Plc",
      "permission_categories": [
        "CBTL"
      ],
      "postcode": "E14 5HP",
      "register_status": "Authorised",
      "sectors": [
        "Investment"
      ],
      "source_url": "https://register.fca.org.uk/s/firm?id=001b000000MfF1EAAV",
      "status": "Authorised",
      "sub_status": null,
      "town": "London",
      "trading_names": [
        "Barclays Investment Bank"
      ]
    }
  ],
  "total": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].firm_id` | The unique internal alphanumeric identifier assigned to the firm by the FCA register. |
| `results[].frn` | The official Firm Reference Number assigned to the entity by the regulator as a string. |
| `results[].name` | The primary registered legal name of the firm. |
| `results[].permission_categories` | An array of regulatory permissions the firm holds, such as Insurance Distribution or Regulated Home Finance. |
| `results[].register_status` | The regulatory standing of the firm on the FCA register, such as Authorised. |
| `results[].sectors` | An array of broad financial market sectors the firm operates within, such as Investment, Mortgage, or Debt. |
| `results[].trading_names` | An array of alternative or commercial trading names used by the firm. |
| `results[].source_url` | The full HTTPS URL pointing to the firm's official profile page on the FCA public register. |
| `total` | The total number of firm records matching the search query across all pages. |
| `next_page` | The integer page number for the next set of results, or null if on the last page. |

### Notes

- Queries with no matches return an HTTP 200 response with a total of 0 and an empty results array.
- Unauthorised firms, clone entities, and scam alerts are hidden by default unless include_unauthorised is set to true.
- Pagination uses 1-based indexing controlled by the page and page_size parameters (defaulting to 20 rows per page).
- Use the returned results[].firm_id value to fetch full regulatory profiles and permission histories via [fca-register/get-firm](/apis/fca-register/get-firm).
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/search-firms.json`](../../../catalog/models/fca-register/search-firms.json) · Store page: https://www.sandbase.ai/model/fca-register/search-firms
