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

Full detail for one part from its JLCPCB detail page: identity, category, package, basic/extended type, stock, assembly and buy price breaks (USD), order quantities, attributes, MSL, ECCN, datasheet and related parts. Address the part by LCSC C-number, by manufacturer part number (resolved through an exact-match search), or by a pasted jlcpcb.com/partdetail URL. An unknown C-number is a not_found failure.

### When to use

After search_parts, or when the caller already has a C-number, MPN or a JLCPCB part URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/get-part" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `component_code` | string | No | LCSC C-number, e.g. C5358. Pattern: ^[Cc][0-9]{1,12}$. |
| `mpn` | string | No | Manufacturer part number, e.g. STM32F103C8T6. Resolved to a C-number by an exact match on the search API; ambiguous MPNs resolve to the first exact match and warn. |
| `url` | string | No | A jlcpcb.com/partdetail/... URL; the last path segment is the C-number. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "assembly_mode": "smtWeld",
  "assembly_prices": [
    {
      "max_qty": 999,
      "min_qty": 1,
      "price": 0.0046
    }
  ],
  "attributes": [
    {
      "name": "Voltage Rating",
      "value": "16V"
    }
  ],
  "attrition_qty": 10,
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
  "observed_at_ms": 1791923070359,
  "package": "0402",
  "pre_order_min_qty": 2578,
  "preferred": false,
  "purchasable": true,
  "purchase_prices": [
    {
      "max_qty": 999,
      "min_qty": 1,
      "price": 0.0044
    }
  ],
  "reel_qty": 10000,
  "related_parts": [
    {
      "component_code": "C307412",
      "manufacturer": "Samsung Electro-Mechanics",
      "mpn": "CL05A104MO5NNNC",
      "price": 0.0065,
      "stock": 0,
      "url": "https://jlcpcb.com/partdetail/291086-CL05A104MO5NNNC/C307412"
    }
  ],
  "rohs": true,
  "stock": 23503516,
  "subcategory": "Multilayer Ceramic Capacitors MLCC - SMD/SMT",
  "subcategory_id": 2929,
  "title": "Samsung Electro-Mechanics CL05B104KO5NNNC",
  "url": "https://jlcpcb.com/partdetail/C1525"
}
```

### Notes

- Data comes from JLCPCB Parts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/get-part.json`](../../../catalog/models/jlcpcb/get-part.json) · Store page: https://www.sandbase.ai/model/jlcpcb/get-part
