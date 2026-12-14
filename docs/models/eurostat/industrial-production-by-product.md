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
  -d '{"model": "eurostat/industrial-production-by-product", "product": "2222"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/industrial-production-by-product', {'product': '2222'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/industrial-production-by-product", {
  "product": "2222"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/industrial-production-by-product", sandbase.Params{
	"product": "2222",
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

This API retrieves annual EU industrial production data (PRODCOM sold production) broken down by reporting country. It returns production values in euros alongside physical quantities, measurement units, and reliability flags for specified products and years. Requests require at least an 8-digit PRODCOM product code or a 4-digit NACE or 6-digit CPA prefix.

### Use cases

- Calculate the total annual production value of plastic packaging products across all EU member states.
- Determine the annual physical volume in kilograms of polyethylene bags produced in Italy.
- Track trends in sold production value and volume for specific manufactured goods across member and candidate states.
- Aggregate manufacturing output across an entire 4-digit NACE industry sector by summing constituent PRODCOM products.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/industrial-production-by-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product": "2222"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product` | string | Yes | PRODCOM code (22221100), or a NACE class (2222) or CPA subcategory (222211) prefix that expands to every PRODCOM code in it. Pattern: ^[0-9]{4}([0-9]{2}([0-9A-Za-z]{2})?)?$. |
| `reporters` | array<string> | No | EU27_2020, member states, EFTA (IS, LI, NO, CH) or candidate countries (AL, BA, GE, MD, ME, MK, RS, TR, UA). Omit for all of them. |
| `year` | number | No | Reference year; omit for the latest year published (PRODCOM is released about ten months after the year ends). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 288,
  "dataset": "DS-059367",
  "observed_at_ms": 1797263096533,
  "product": "2222",
  "rows": [
    {
      "product": "22221100",
      "product_label": "Sacks and bags of polymers of ethylene (including cones)",
      "quantity": 4705382088,
      "quantity_flag": ":E",
      "quantity_unit": "KG",
      "reporter": "EU27_2020",
      "reporter_label": "European Union - 27 countries (AT, BE, BG, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK)",
      "value_eur": 8732208138,
      "value_flag": ":E"
    }
  ],
  "source_url": "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-059367?freq=A&reporter=EU27_2020&reporter=AT&reporter=BE&reporter=BG&reporter=C...",
  "title": "Sold production, exports and imports by PRODCOM List (CPA 2.2)",
  "updated": "2026-11-27T11:00:00+0100",
  "year": "2025"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of production records returned in the response array. |
| `dataset` | The Eurostat Comext dataset identifier used for the query, such as DS-059367 for 2025 onwards or DS-059358 for earlier years. |
| `rows[].product` | The 8-character PRODCOM product classification code for the row. |
| `rows[].product_label` | The official text description of the manufactured product. |
| `rows[].reporter` | The country code or geopolitical aggregate code of the reporting entity, such as EU27_2020 or a two-letter country code. |
| `rows[].quantity` | The physical volume of sold production measured in the unit specified by quantity_unit. |
| `rows[].quantity_unit` | The physical measurement unit corresponding to the quantity, such as KG. |
| `rows[].value_eur` | The monetary value of sold production expressed in euros. |
| `rows[].value_flag` | The Eurostat data flag describing the status of the value, such as :C for confidential, :E for estimate, or :R for rounded. |
| `year` | The reference year of the production data as a string. |

### Notes

- The product parameter accepts an 8-character PRODCOM code, a 4-digit NACE class, or a 6-digit CPA prefix; prefixes automatically expand to include all matching PRODCOM codes.
- Withheld confidential values (:C) or low-reliability national figures (:U) appear as null with their respective flags, making arithmetic sums across product rows a lower bound.
- Omitted years default to the most recent published annual dataset, which typically appears roughly ten months after the calendar year concludes.
- For physical goods crossing borders rather than domestic production figures, see [eurostat/goods-trade-by-product](/apis/eurostat/goods-trade-by-product).
- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/industrial-production-by-product.json`](../../../catalog/models/eurostat/industrial-production-by-product.json) · Store page: https://www.sandbase.ai/model/eurostat/industrial-production-by-product
