# Eurostat Goods Trade by Product API: pricing, parameters and code examples

`eurostat/goods-trade-by-product` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Questions like 'EU imports of HS 8541 from China by month this year' or 'German exports of HS 870380 to the US since January'.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/goods-trade-by-product", "partners": ["CN"], "product": "8541", "since": "2026-01"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/goods-trade-by-product', {'partners': ['CN'], 'product': '8541', 'since': '2026-01'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/goods-trade-by-product", {
  "partners": [
    "CN"
  ],
  "product": "8541",
  "since": "2026-01"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/goods-trade-by-product", sandbase.Params{
	"partners": []any{"CN"},
	"product": "8541",
	"since": "2026-01",
})
```

Same call via the path form: `POST /v1/api/eurostat/goods-trade-by-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `flow` | string |  | Flow.  |
| `since` | string | yes | First month to include (2026-01). Pattern: ^[0-9]{4}-(0[1-9]\|1[0-2])$.  |
| `until` | string |  | Last month to include; omit for every month published since since. Pattern: ^[0-9]{4}-(0[1-9]\|1[0-2])$.  |
| `product` | string | yes | HS chapter (85), heading (8541), subheading (854143) or CN8 code (85414300). Pattern: ^[0-9]{2}([0-9]{2}){0,3}$.  |
| `partners` | array | yes | Partner countries as ISO 3166 alpha-2 codes (CN, US, JP), or EXT_EU27_2020 (all non-EU partners), INT_EU27_2020 (other member states), WORLD (all partners; member-state reporters only).  |
| `reporter` | string |  | EU27_2020 for the European Union, or a member state (DE, FR, ...).  |

## Details

This API retrieves monthly EU international trade in goods data from Eurostat's Comext database (dataset DS-045409). It returns trade values, net mass in 100 kg, and supplementary units for specific goods, reporting EU entities, trade flows, and partner countries over a defined time range. Queries require a product code, trade flow, reporter code, one or more partner codes, and a starting month.

### Use cases

- Track monthly EU imports of solar cells and semiconductors (HS 8541) from China.
- Monitor German automotive exports (HS 870380) to the United States over recent months.
- Analyze total extra-EU trade volumes by querying reporter EU27_2020 against partner EXT_EU27_2020.
- Measure shifts in bilateral trade values and quantities between specific EU member states and global trading partners.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/goods-trade-by-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"partners": ["CN"], "product": "8541", "since": "2026-01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `flow` | string | No | Flow. |
| `partners` | array<string> | Yes | Partner countries as ISO 3166 alpha-2 codes (CN, US, JP), or EXT_EU27_2020 (all non-EU partners), INT_EU27_2020 (other member states), WORLD (all partners; member-state reporters only). |
| `product` | string | Yes | HS chapter (85), heading (8541), subheading (854143) or CN8 code (85414300). Pattern: ^[0-9]{2}([0-9]{2}){0,3}$. |
| `reporter` | string | No | EU27_2020 for the European Union, or a member state (DE, FR, ...). |
| `since` | string | Yes | First month to include (2026-01). Pattern: ^[0-9]{4}-(0[1-9]/1[0-2])$. |
| `until` | string | No | Last month to include; omit for every month published since since. Pattern: ^[0-9]{4}-(0[1-9]/1[0-2])$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 9,
  "dataset": "DS-045409",
  "flow": "imports",
  "observed_at_ms": 1797263097190,
  "product": "8541",
  "product_label": "Diodes, transistors and similar semiconductor devices; photosensitive semiconductor devices, incl. photovoltaic cells whether or not assembled in modules or ...",
  "reporter": "EU27_2020",
  "reporter_label": "European Union - 27 countries (AT, BE, BG, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK)",
  "rows": [
    {
      "partner": "CN",
      "partner_label": "China",
      "period": "2026-01",
      "quantity_100kg": 3164511.11,
      "supplementary_quantity": null,
      "value_eur": 748732923
    }
  ],
  "source_url": "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409?freq=M&reporter=EU27_2020&partner=CN&product=8541&flow=1&indicators=VALU...",
  "title": "EU trade since 1988 by HS2-4-6 and CN8",
  "updated": "2026-11-13T11:00:00+0100"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of trade record rows returned in the response. |
| `dataset` | The Eurostat Comext dataset identifier, such as DS-045409. |
| `product_label` | The full text description of the queried HS or CN product code. |
| `reporter_label` | The descriptive label of the declaring European Union entity or member state. |
| `rows[].partner` | The ISO 3166 alpha-2 country code or aggregate code representing the trading partner. |
| `rows[].period` | The reporting month formatted as YYYY-MM. |
| `rows[].quantity_100kg` | The net trade mass recorded in units of 100 kilograms. |
| `rows[].supplementary_quantity` | The trade volume in secondary units such as pieces or liters, or null if not applicable to the product. |
| `rows[].value_eur` | The total declared trade value expressed in euros. |
| `updated` | The timestamp indicating when the Eurostat source data was last updated, formatted with timezone offset. |

### Notes

- Product codes must be 2, 4, 6, or 8 digits representing an HS chapter, heading, subheading, or CN8 code.
- Periods with zero declared trade and months newer than the latest Eurostat release (typically a six-week lag) are omitted from the results rather than returned as zero values.
- Only EU member states and EU27_2020 are valid reporters; commercial reuse excludes non-EU reporters and Austrian CN8-level details.
- To analyze broader domestic manufacturing volumes alongside trade data, consult [eurostat/industrial-production-by-product](/apis/eurostat/industrial-production-by-product).
- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/goods-trade-by-product.json`](../../../catalog/models/eurostat/goods-trade-by-product.json) · Store page: https://www.sandbase.ai/model/eurostat/goods-trade-by-product
