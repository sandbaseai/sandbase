# Eurostat Industrial Production by Product API: pricing, parameters and code examples

`eurostat/industrial-production-by-product` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Questions like 'EU production value of plastic packaging by country' or 'how many tonnes of polyethylene bags did Italy produce in 2024'.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/industrial-production-by-product", "product": "8541"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/industrial-production-by-product', {'product': '8541'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/industrial-production-by-product", {
  "product": "8541"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/industrial-production-by-product", sandbase.Params{
	"product": "8541",
})
```

Same call via the path form: `POST /v1/api/eurostat/industrial-production-by-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | Reference year; omit for the latest year published (PRODCOM is released about ten months after the year ends).  |
| `product` | string | yes | PRODCOM code (22221100), or a NACE class (2222) or CPA subcategory (222211) prefix that expands to every PRODCOM code in it. Pattern: ^[0-9]{4}([0-9]{2}([0-9A-Za-z]{2})?)?$.  |
| `reporters` | array |  | EU27_2020, member states, EFTA (IS, LI, NO, CH) or candidate countries (AL, BA, GE, MD, ME, MK, RS, TR, UA). Omit for all of them.  |

## Details

Annual EU industrial production (PRODCOM sold production) from Eurostat's Comext database, by reporting country: sold production value in euro, quantity and its unit, each with Eurostat's flag. product is an 8-character PRODCOM code (22221100) or a 4-digit NACE class / 6-digit CPA prefix that expands to every PRODCOM code in it (2222 = plastic packing goods). Years from 2025 come from DS-059367 (PRODCOM List, CPA 2.2), earlier years from DS-059358 (NACE Rev. 2 PRODCOM List); some codes differ between the two lists. Flags: ':C' confidential (value withheld), ':E' estimate, ':U' low reliability (withheld nationally but included in the EU total), ':R' rounded, '-' not applicable. Reporters are EU27_2020, the member states, EFTA and EU candidate countries, the countries Eurostat's reuse notice allows for commercial reuse.

### When to use

Questions like 'EU production value of plastic packaging by country' or 'how many tonnes of polyethylene bags did Italy produce in 2024'. Pass a NACE class for a product family and sum the product rows per country; withheld values are null with their flag, so a sum is a lower bound.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/industrial-production-by-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "8541"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product` | string | Yes | PRODCOM code (22221100), or a NACE class (2222) or CPA subcategory (222211) prefix that expands to every PRODCOM code in it. Pattern: ^[0-9]{4}([0-9]{2}([0-9A-Za-z]{2})?)?$. |
| `reporters` | array<string> | No | EU27_2020, member states, EFTA (IS, LI, NO, CH) or candidate countries (AL, BA, GE, MD, ME, MK, RS, TR, UA). Omit for all of them. |
| `year` | number | No | Reference year; omit for the latest year published (PRODCOM is released about ten months after the year ends). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 24,
  "dataset": "DS-059367",
  "observed_at_ms": 1795303482716,
  "product": "2222",
  "rows": [
    {
      "product": "22221100",
      "product_label": "Sacks and bags of polymers of ethylene (including cones)",
      "quantity": 321723675,
      "quantity_flag": null,
      "quantity_unit": "KG",
      "reporter": "DE",
      "reporter_label": "Germany (incl. German Democratic Republic 'DD' from 1991)",
      "value_eur": 1167120000,
      "value_flag": null
    }
  ],
  "source_url": "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-059367?freq=A&reporter=DE&reporter=FR&reporter=IT&product=22221100&product=2222...",
  "title": "Sold production, exports and imports by PRODCOM List (CPA 2.2)",
  "updated": "2026-11-10T11:00:00+0100",
  "year": "2025"
}
```

### Notes

- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/industrial-production-by-product.json`](../../../catalog/models/eurostat/industrial-production-by-product.json) · Store page: https://www.sandbase.ai/model/eurostat/industrial-production-by-product
