# Eurostat City Price Parities API: pricing, parameters and code examples

`eurostat/city-price-parities` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The 'how expensive is EU city X relative to Brussels' question at half-year granularity.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/city-price-parities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/city-price-parities', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/city-price-parities", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/city-price-parities", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eurostat/city-price-parities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `since` | string |  | First half-year period to include (2025-S1). Pattern: ^[0-9]{4}-S[12]$.  |
| `until` | string |  | Pattern: ^[0-9]{4}-S[12]$.  |
| `cities` | array |  | geo codes of the dataset (BE_CAP, DE_CAP, FR_CAP, ...). Omit for all cities.  |
| `coicop` | string |  | TOTAL or TOT_X_CP041_042 (total except actual rents).  |

## Details

Semi-annual purchasing power parities for 33 EU/UK capital and duty-station cities relative to Brussels (= 1) from dataset prc_colc_ppptot: the only city-level price comparison Eurostat posts. It is the staff-remuneration correction-coefficient dataset (COICOP TOTAL or TOTAL except actual rents), not a general consumer price level index. City codes are Eurostat geo codes such as BE_CAP (Brussels), DE_CAP (Berlin), DE_DEL2 (Munich), FR_CAP (Paris), IT_DEL (Varese), NL_DEL (Den Haag).

### When to use

The 'how expensive is EU city X relative to Brussels' question at half-year granularity. Omit cities for all 33; use since/until for a period range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/city-price-parities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cities` | array<string> | No | geo codes of the dataset (BE_CAP, DE_CAP, FR_CAP, ...). Omit for all cities. |
| `coicop` | string | No | TOTAL or TOT_X_CP041_042 (total except actual rents). |
| `since` | string | No | First half-year period to include (2025-S1). Pattern: ^[0-9]{4}-S[12]$. |
| `until` | string | No | Pattern: ^[0-9]{4}-S[12]$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coicop": "TOTAL",
  "coicop_label": "Total",
  "count": 631,
  "dataset": "prc_colc_ppptot",
  "observed_at_ms": 1797196895887,
  "rows": [
    {
      "city_code": "BE_CAP",
      "city_label": "Bruxelles/Brussel",
      "index_brussels_1": 1,
      "period": "2010-S2",
      "status": null
    }
  ],
  "source_url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_colc_ppptot?coicop=TOTAL&lang=en",
  "title": "Purchasing Power Parities in the European Union (Duty stations) - index (Brussels = 1)",
  "updated": "2026-12-01T23:00:00+0100",
  "url": "https://ec.europa.eu/eurostat/databrowser/view/prc_colc_ppptot/default/table?lang=en"
}
```

### Notes

- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/city-price-parities.json`](../../../catalog/models/eurostat/city-price-parities.json) · Store page: https://www.sandbase.ai/model/eurostat/city-price-parities
