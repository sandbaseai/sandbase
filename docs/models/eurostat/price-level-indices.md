# Eurostat Price Level Indices API: pricing, parameters and code examples

`eurostat/price-level-indices` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The 'how expensive is country X relative to the EU' question.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/price-level-indices"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/price-level-indices', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/price-level-indices", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/price-level-indices", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eurostat/price-level-indices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `geo` | array |  | Eurostat geo codes (DE, FR, EU27_2020, EA20, US, JP, ...). Omit for every reporting country.  |
| `year` | number |  | One reference year. Omit (with since/until) for a time range.  |
| `since` | string |  | Pattern: ^[0-9]{4}$.  |
| `until` | string |  | Pattern: ^[0-9]{4}$.  |
| `category` | string |  | PPP_CAT18 analytical category code (A01 actual individual consumption, GDP, A0101 food and non-alcoholic beverages, ...). Pattern: ^[A-Za-z0-9_]{1,32}$.  |

## Details

This API returns comparative country-level price level indices from Eurostat dataset prc_ppp_ind_1 benchmarked against the EU average (EU27_2020 = 100). Users can query by analytical expenditure category, country codes, and specific years or multi-year ranges. If no parameters are passed, it defaults to actual individual consumption across all available countries and years.

### Use cases

- Compare overall household consumption price levels between individual European countries and the EU average.
- Track long-term changes in relative national price levels over time for specific categories like food or housing.
- Evaluate cross-country cost differences between EU member states, candidate nations, the US, and Japan.
- Benchmark GDP-level purchasing power parity indices across reporting economies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/price-level-indices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | PPP_CAT18 analytical category code (A01 actual individual consumption, GDP, A0101 food and non-alcoholic beverages, ...). Pattern: ^[A-Za-z0-9_]{1,32}$. |
| `geo` | array<string> | No | Eurostat geo codes (DE, FR, EU27_2020, EA20, US, JP, ...). Omit for every reporting country. |
| `since` | string | No | Pattern: ^[0-9]{4}$. |
| `until` | string | No | Pattern: ^[0-9]{4}$. |
| `year` | number | No | One reference year. Omit (with since/until) for a time range. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": "A01",
  "category_label": "Actual individual consumption",
  "count": 1335,
  "dataset": "prc_ppp_ind_1",
  "indicator": "PLI_EU27_2020",
  "indicator_label": "Price level indices (EU27_2020=100)",
  "observed_at_ms": 1797196897763,
  "rows": [
    {
      "geo": "EU27_2020",
      "geo_label": "European Union - 27 countries (from 2020)",
      "price_level_index": 100,
      "status": null,
      "year": "1995"
    }
  ],
  "source_url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_ppp_ind_1?indic_ppp=PLI_EU27_2020&ppp_cat18=A01&lang=en",
  "title": "Purchasing power parities, price level indices, nominal and real expenditures by analytical categories - based on COICOP 2018",
  "updated": "2026-07-09T23:00:00+0200",
  "url": "https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind_1/default/table?lang=en"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `category` | The PPP_CAT18 analytical category code queried, such as A01 for actual individual consumption. |
| `category_label` | The full descriptive name of the queried analytical expenditure category. |
| `count` | The total number of observation records returned in the response. |
| `rows[].geo` | The Eurostat country or regional aggregate code, such as EU27_2020, DE, or US. |
| `rows[].geo_label` | The plain-text label for the reporting country or country grouping. |
| `rows[].price_level_index` | The comparative price level index relative to the EU27 average baseline of 100. |
| `rows[].status` | A statistical flag or observation status code, or null if standard data. |
| `rows[].year` | The reference year for the price level observation, represented as a four-digit string. |
| `updated` | The ISO 8601 timestamp with timezone offset indicating when the underlying Eurostat dataset was last updated. |

### Notes

- Years can be filtered using the single `year` parameter or bound by `since` and `until` using four-digit strings (YYYY); omitting all three returns the full historical series.
- Geographic filters take an array of Eurostat codes like DE, FR, or US; omit the `geo` parameter to receive all available countries and regional aggregates.
- This dataset tracks national-level indices only; for subnational municipal comparisons, see the [eurostat/city-price-parities](/apis/eurostat/city-price-parities) API.
- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/price-level-indices.json`](../../../catalog/models/eurostat/price-level-indices.json) · Store page: https://www.sandbase.ai/model/eurostat/price-level-indices
