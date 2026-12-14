# JLCPCB Parts Search Parts API: pricing, parameters and code examples

`jlcpcb/search-parts` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find candidate parts for a keyword, part number or category; page through a category; then call get_part with a returned component_code for the full detail.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The JLCPCB Parts Search Parts API searches the JLCPCB electronic component library and returns paginated part listings with current stock, price breaks, packages, and technical specifications. It requires at least one search criterion among a text query, category, or subcategory, and supports optional filtering by manufacturer, package, stock availability tab, and library type.

### Use cases

- Search for JLCPCB component candidates by manufacturer part number or generic keyword.
- Browse and paginate through all parts within a specific category or subcategory.
- Identify exact matches versus fuzzy-matched alternative parts for an LCSC C-number.
- Retrieve component codes and price tier breaks to prepare parts lists for assembly orders.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/search-parts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "stm32f103c8t6"}'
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
  "availability": "all",
  "category": null,
  "count": 25,
  "currency": "USD",
  "next_page": 2,
  "observed_at_ms": 1797262597994,
  "page": 1,
  "page_size": 25,
  "parts": [
    {
      "assembly_prices": [
        {
          "max_qty": 9,
          "min_qty": 1,
          "price": 1.446
        }
      ],
      "attributes": [
        {
          "name": "EEPROM",
          "value": "-"
        }
      ],
      "attrition_qty": 0,
      "category": "Embedded Processors & Controllers",
      "component_code": "C8734",
      "datasheet_url": "https://www.lcsc.com/datasheet/lcsc_datasheet_2302211130_STMicroelectronics-STM32F103C8T6_C8734.pdf",
      "description": "-40℃~+85℃ 12bit 20KB 2V~3.6V 32 Bit 37 64KB 72MHz ARM Cortex-M3 Built-in FLASH LQFP-48(7x7) Microcontrollers (MCU/MPU/SOC) ROHS",
      "exact_match": true,
      "lcsc_url": "https://www.lcsc.com/product-detail/microcontrollers-mcu-mpu-soc_stmicroelectronics-stm32f103c8t6_C8734.html",
      "library_type": "extended",
      "manufacturer": "STMicroelectronics",
      "min_assembly_qty": 0,
      "min_order_qty": 1,
      "mpn": "STM32F103C8T6",
      "package": "LQFP-48(7x7)",
      "preferred": true,
      "purchasable": true,
      "purchase_prices": [
        {
          "max_qty": 9,
          "min_qty": 1,
          "price": 1.393
        }
      ],
      "reel_qty": 250,
      "rohs": true,
      "stock": 138790,
      "subcategory": "Microcontrollers (MCU/MPU/SOC)",
      "url": "https://jlcpcb.com/partdetail/STMicroelectronics-STM32F103C8T6/C8734"
    }
  ],
  "query": "stm32f103c8t6",
  "subcategory": null,
  "total": 26,
  "total_pages": 2,
  "url": "https://jlcpcb.com/parts/componentSearch?searchTxt=stm32f103c8t6"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `parts[].component_code` | The unique LCSC/JLCPCB part identifier (C-number), such as C8734. |
| `parts[].mpn` | The manufacturer part number as designated by the component maker. |
| `parts[].exact_match` | Boolean indicating whether the part's component code or MPN precisely equals the search query. |
| `parts[].stock` | The current quantity of the part available in inventory as an integer. |
| `parts[].library_type` | The classification of the part, indicating whether it is a basic or extended library component. |
| `parts[].assembly_prices[].price` | The per-unit assembly cost in USD for the specified quantity tier defined by min_qty and max_qty. |
| `parts[].purchase_prices[].price` | The per-unit component purchase cost in USD for the specified quantity tier. |
| `parts[].datasheet_url` | The direct URL to the component's PDF datasheet document. |
| `parts[].attributes[]` | A list of key-value specification pairs describing the component's electrical and physical properties. |
| `total` | The total number of components matching the search criteria across all pages. |

### Notes

- At least one of `query`, `category`, or `subcategory` must be provided in the request body; category names must match values returned by [jlcpcb/list-categories](/apis/jlcpcb/list-categories).
- Because search matching is fuzzy, inspect `parts[].exact_match` to distinguish the precise MPN or C-number match from related substitutions.
- Pagination is controlled using `page` and `page_size`, with the next page number provided in `next_page` until `total_pages` is reached.
- Pass a retrieved `parts[].component_code` to [jlcpcb/get-part](/apis/jlcpcb/get-part) to fetch comprehensive technical details and images for a single part.
- Data comes from JLCPCB Parts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/search-parts.json`](../../../catalog/models/jlcpcb/search-parts.json) · Store page: https://www.sandbase.ai/model/jlcpcb/search-parts
