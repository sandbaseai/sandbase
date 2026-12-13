# JLCPCB Parts Search Parts API: pricing, parameters and code examples

`jlcpcb/search-parts` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find candidate parts for a keyword, part number or category; page through a category; then call get_part with a returned component_code for the full detail.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/search-parts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jlcpcb/search-parts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("jlcpcb/search-parts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "jlcpcb/search-parts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/jlcpcb/search-parts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `query` | string |  | Keyword, LCSC C-number or manufacturer part number. At least one of query, category or subcategory is required.  |
| `category` | string |  | Top-level category name exactly as list_categories returns it, e.g. `Embedded Processors & Controllers`.  |
| `packages` | array |  | Restrict to these package strings as JLCPCB spells them (e.g. `TQFP-100(14x14)`, `0402`).  |
| `page_size` | number |  | Page size.  |
| `subcategory` | string |  | Second-level category name exactly as list_categories returns it, e.g. `Programmable Logic Device (CPLDs/FPGAs)`. Requires category.  |
| `availability` | string |  | JLCPCB's result tabs: `stock` = parts in JLCPCB's own assembly stock, `buy` = global sourcing (purchasable on request), `post` = consignment / pre-order, `all` = every tab.  |
| `library_type` | string |  | Restrict to Basic (no hand-loading fee) or Extended assembly parts.  |
| `manufacturers` | array |  | Restrict to these manufacturer names as JLCPCB spells them (e.g. `Lattice`, `Intel/Altera`).  |

## Details

This API searches the JLCPCB parts catalog and returns matching components with stock counts, package formats, and pricing tiers. It requires at least one of `query`, `category`, or `subcategory` to be specified in the request. Callers can further refine searches using package types, manufacturer names, sorting rules, and assembly library classifications.

### Use cases

- Look up candidate parts by manufacturer part number or JLCPCB C-number.
- Browse components inside a specific category while filtering by package footprint.
- Filter for basic library components to avoid extended library feeder setup fees.
- Locate available stock alternatives when a target microcontroller or passive component is unavailable.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/search-parts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `availability` | string | No | JLCPCB's result tabs: `stock` = parts in JLCPCB's own assembly stock, `buy` = global sourcing (purchasable on request), `post` = consignment / pre-order, `all` = every tab. |
| `category` | string | No | Top-level category name exactly as list_categories returns it, e.g. `Embedded Processors & Controllers`. |
| `library_type` | string | No | Restrict to Basic (no hand-loading fee) or Extended assembly parts. |
| `manufacturers` | array<string> | No | Restrict to these manufacturer names as JLCPCB spells them (e.g. `Lattice`, `Intel/Altera`). |
| `packages` | array<string> | No | Restrict to these package strings as JLCPCB spells them (e.g. `TQFP-100(14x14)`, `0402`). |
| `page` | number | No | Page. |
| `page_size` | number | No | Page size. |
| `query` | string | No | Keyword, LCSC C-number or manufacturer part number. At least one of query, category or subcategory is required. |
| `sort` | string | No | Sort. |
| `subcategory` | string | No | Second-level category name exactly as list_categories returns it, e.g. `Programmable Logic Device (CPLDs/FPGAs)`. Requires category. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f778cc7380b7e188cb3fac3688b06f1d8094f2e9a8d7ed0c92e04f1d695efa67",
      "capability": "electronic-components/search_parts",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: give a `query`, a `category`, or both",
        "status": 400
      },
      "feedbackRef": "a9vDsxJJhyw",
      "feedbackToken": "v1.WyJmNzc4Y2M3MzgwYjdlMTg4Y2IzZmFjMzY4OGIwNmYxZDgwOTRmMmU5YThkN2VkMGM5MmUwNGYxZDY5NWVmYTY3IiwiamxjcGNiLWNvbSIsImVsZWN0cm9uaWMtY29tcG9uZW50cy9zZWFyY2hfcGFydH...",
      "provider": "jlcpcb-com",
      "providerRequestId": "faf57436-b9d3-482f-8d03-42c43d693204",
      "workflowRunId": "faf57436-b9d3-482f-8d03-42c43d693204"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier assigned to the search operation. |
| `alexandria[].capability` | The capability name corresponding to this search routine, such as `electronic-components/search_parts`. |
| `alexandria[].error.code` | Machine-readable error identifier indicating why a request failed validation, such as `invalid_option`. |
| `alexandria[].error.message` | Human-readable explanation of input validation or workflow failures. |
| `alexandria[].error.status` | HTTP status code associated with the operation error. |
| `alexandria[].provider` | Identifier of the upstream catalog provider handling the request. |
| `alexandria[].workflowRunId` | Unique run identifier representing the execution instance of the request pipeline. |

### Notes

- At least one of `query`, `category`, or `subcategory` is required; passing an empty request results in an `invalid_option` error.
- Category and subcategory values must match the exact taxonomy names provided by [jlcpcb/list-categories](/apis/jlcpcb/list-categories).
- Pagination is controlled using the `page` and `page_size` numeric parameters.
- Keyword searches use fuzzy matching, so retrieve individual component codes and confirm specifications with [jlcpcb/get-part](/apis/jlcpcb/get-part).
- Data comes from JLCPCB Parts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/search-parts.json`](../../../catalog/models/jlcpcb/search-parts.json) · Store page: https://www.sandbase.ai/model/jlcpcb/search-parts
