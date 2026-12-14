# JLCPCB Parts Get Part API: pricing, parameters and code examples

`jlcpcb/get-part` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/get-part"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jlcpcb/get-part', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("jlcpcb/get-part", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "jlcpcb/get-part", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/jlcpcb/get-part` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mpn` | string |  | Manufacturer part number, e.g. STM32F103C8T6. Resolved to a C-number by an exact match on the search API; ambiguous MPNs resolve to the first exact match and warn.  |
| `url` | string |  | A jlcpcb.com/partdetail/... URL; the last path segment is the C-number.  |
| `component_code` | string |  | LCSC C-number, e.g. C5358. Pattern: ^[Cc][0-9]{1,12}$.  |

## Details

The JLCPCB Parts Get Part API returns detailed specifications, pricing tiers, stock availability, and metadata for a single electronic component. Callers identify the target component using an LCSC C-number, a manufacturer part number, or a full JLCPCB part URL. The response includes technical attributes, datasheet links, assembly constraints, and related alternative parts.

### Use cases

- Check current stock counts and quantity-based pricing breaks before generating a bill of materials.
- Verify component package footprints, MSL ratings, and electrical specifications against design requirements.
- Retrieve direct PDF datasheet links and compliance codes like ECCN and RoHS status.
- Find alternative part numbers and stock levels when a primary component is unavailable.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/get-part" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"component_code": "C1525"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `component_code` | string | No | LCSC C-number, e.g. C5358. Pattern: ^[Cc][0-9]{1,12}$. |
| `mpn` | string | No | Manufacturer part number, e.g. STM32F103C8T6. Resolved to a C-number by an exact match on the search API; ambiguous MPNs resolve to the first exact match and warn. |
| `url` | string | No | A jlcpcb.com/partdetail/... URL; the last path segment is the C-number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "assembly_mode": "smtWeld",
  "assembly_prices": [
    {
      "max_qty": 999,
      "min_qty": 1,
      "price": 0.0021
    }
  ],
  "attributes": [
    {
      "name": "Voltage Rating",
      "value": "16V"
    }
  ],
  "attrition_qty": 15,
  "category": "Capacitors",
  "category_id": 2,
  "component_code": "C1525",
  "consign_allowed": true,
  "currency": "USD",
  "datasheet_url": "https://www.lcsc.com/datasheet/lcsc_datasheet_2304140030_Samsung-Electro-Mechanics-CL05B104KO5NNNC_C1525.pdf",
  "description": "100nF 16V X7R ±10% 0402 Multilayer Ceramic Capacitors MLCC - SMD/SMT ROHS",
  "eccn": "EAR99",
  "lcsc_url": "https://www.lcsc.com/product-detail/multilayer-ceramic-capacitors-mlcc-smd-smt_samsung-electro-mechanics-cl05b104ko5nnnc_C1525.html",
  "library_type": "basic",
  "manufacturer": "Samsung Electro-Mechanics",
  "min_assembly_qty": 20,
  "min_order_qty": 1,
  "mpn": "CL05B104KO5NNNC",
  "msl": "MSL 1",
  "observed_at_ms": 1797262594416,
  "package": "0402",
  "pre_order_min_qty": 6941,
  "preferred": false,
  "purchasable": true,
  "purchase_prices": [
    {
      "max_qty": 999,
      "min_qty": 1,
      "price": 0.002
    }
  ],
  "reel_qty": 10000,
  "related_parts": [
    {
      "component_code": "C7588166",
      "manufacturer": "Samsung Electro-Mechanics",
      "mpn": "CL05B104KO5NNWC",
      "price": 0.0398,
      "stock": 0,
      "url": "https://jlcpcb.com/partdetail/8706692-CL05B104KO5NNWC/C7588166"
    }
  ],
  "rohs": true,
  "stock": 34776136,
  "subcategory": "Multilayer Ceramic Capacitors MLCC - SMD/SMT",
  "subcategory_id": 2929,
  "title": "Samsung Electro-Mechanics CL05B104KO5NNNC",
  "url": "https://jlcpcb.com/partdetail/C1525"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `component_code` | The unique LCSC identifier for the part, starting with 'C' followed by digits. |
| `library_type` | The JLCPCB library classification, indicating whether the part is 'basic' or 'extended'. |
| `stock` | The total number of units currently available in stock. |
| `assembly_prices[].price` | Unit assembly cost in USD for the specific quantity range defined by min_qty and max_qty. |
| `attributes[].name` | The label of a technical specification, such as Voltage Rating or Capacitance. |
| `attributes[].value` | The measured value and unit corresponding to the technical specification name. |
| `datasheet_url` | A direct URL to download the manufacturer or distributor datasheet PDF. |
| `min_assembly_qty` | The minimum order quantity required when scheduling PCBA assembly. |
| `related_parts[].mpn` | The manufacturer part number of a recommended alternative or variant component. |

### Notes

- Target parts can be looked up by `component_code` (e.g., C1525), exact `mpn`, or a JLCPCB detail `url`.
- If an MPN matches multiple parts, the API selects the first exact match and emits a warning; use [jlcpcb/search-parts](/apis/jlcpcb/search-parts) to review all candidate parts first.
- Passing an invalid or nonexistent C-number results in a `not_found` error response.
- Data comes from JLCPCB Parts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/get-part.json`](../../../catalog/models/jlcpcb/get-part.json) · Store page: https://www.sandbase.ai/model/jlcpcb/get-part
