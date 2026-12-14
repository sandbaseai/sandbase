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

Search the JLCPCB parts library. Accepts a free-text keyword (description words, an LCSC C-number such as C5358, or a manufacturer part number such as STM32F103C8T6) and/or a category, with optional manufacturer, package, availability tab, basic/extended and sort filters. Returns one page of parts with stock, assembly and buy price breaks (USD), package, type, attributes, datasheet and canonical URLs. Keyword matching is fuzzy on the source: an unknown C-number still returns similar parts, so `exact_match` marks rows whose C-number or MPN equals the query.

### When to use

Find candidate parts for a keyword, part number or category; page through a category; then call get_part with a returned component_code for the full detail.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "availability": "all",
  "category": null,
  "count": 5,
  "currency": "USD",
  "next_page": 2,
  "observed_at_ms": 1791923060773,
  "page": 1,
  "page_size": 5,
  "parts": [
    {
      "assembly_prices": [
        {
          "max_qty": 2,
          "min_qty": 1,
          "price": 35.4184
        }
      ],
      "attributes": [
        {
          "name": "Number of Macrocells",
          "value": "980"
        }
      ],
      "attrition_qty": 0,
      "category": "Embedded Processors & Controllers",
      "component_code": "C5358",
      "datasheet_url": "https://www.lcsc.com/datasheet/lcsc_datasheet_1809301911_Intel-Altera-EPM1270T144C5N_C5358.pdf",
      "description": "0℃~+85℃ 1270 2.5V、3.3V Other PLDs TQFP-144(20x20) Programmable Logic Device (CPLDs/FPGAs) ROHS",
      "exact_match": true,
      "lcsc_url": "https://www.lcsc.com/product-detail/programmable-logic-device-cplds-fpgas_intel-altera-epm1270t144c5n_C5358.html",
      "library_type": "extended",
      "manufacturer": "Intel/Altera",
      "min_assembly_qty": 0,
      "min_order_qty": 1,
      "mpn": "EPM1270T144C5N",
      "package": "TQFP-144(20x20)",
      "preferred": false,
      "purchasable": true,
      "purchase_prices": [
        {
          "max_qty": 2,
          "min_qty": 1,
          "price": 34.1186
        }
      ],
      "reel_qty": 60,
      "rohs": true,
      "stock": 204,
      "subcategory": "Programmable Logic Device (CPLDs/FPGAs)",
      "url": "https://jlcpcb.com/partdetail/IntelAltera-EPM1270T144C5N/C5358"
    }
  ],
  "query": "C5358",
  "subcategory": null,
  "total": 9,
  "total_pages": 2,
  "url": "https://jlcpcb.com/parts/componentSearch?searchTxt=C5358"
}
```

### Notes

- Data comes from JLCPCB Parts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/search-parts.json`](../../../catalog/models/jlcpcb/search-parts.json) · Store page: https://www.sandbase.ai/model/jlcpcb/search-parts
