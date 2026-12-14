# Eurostat Query Data API: pricing, parameters and code examples

`eurostat/query-data` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Any dataset code from search_datasets once get_dataset has shown its dimensions and codes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/query-data", "code": "prc_colc_ppptot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/query-data', {'code': 'prc_colc_ppptot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/query-data", {
  "code": "prc_colc_ppptot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/query-data", sandbase.Params{
	"code": "prc_colc_ppptot",
})
```

Same call via the path form: `POST /v1/api/eurostat/query-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string | yes | Dataset or table code (prc_ppp_ind_1, tec00120, urb_cecfi). Pattern: ^[A-Za-z0-9_]{1,64}$.  |
| `lang` | string |  | Lang.  |
| `time` | array |  | Exact periods to keep (2024, 2025-S1, 2026-Q1, 2026-07).  |
| `since` | string |  | sinceTimePeriod: first period to include. Pattern: ^[0-9]{4}(-(S[12]\|Q[1-4]\|[0-9]{2}))?$.  |
| `until` | string |  | untilTimePeriod: last period to include. Pattern: ^[0-9]{4}(-(S[12]\|Q[1-4]\|[0-9]{2}))?$.  |
| `filters` | object |  | Dimension id (as listed by get_dataset, e.g. geo, indic_ppp, ppp_cat18, cities) -> codes to keep. An unknown dimension id is rejected upstream (400) and reported as invalid_input; an unknown code yields not_found.  |

## Details

This API queries and extracts flattened statistical data from any Eurostat dataset using its code. It accepts dimension filters, language options, and specific time windows to slice the statistical cube into individual cell observations. It returns dimension metadata alongside a flat list of observations containing dimension keys, observation periods, values, and status flags.

### Use cases

- Retrieve historical purchasing power parity indices across specific European duty stations for compensation modeling.
- Fetch customized time series slices for macroeconomic indicators discovered through the Eurostat catalog.
- Extract filtered demographic or economic metrics across regional geographical codes for benchmarking.
- Download observation data for specific unit types and product classifications within Eurostat reporting tables.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/query-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"code": "prc_colc_ppptot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | Yes | Dataset or table code (prc_ppp_ind_1, tec00120, urb_cecfi). Pattern: ^[A-Za-z0-9_]{1,64}$. |
| `filters` | object | No | Dimension id (as listed by get_dataset, e.g. geo, indic_ppp, ppp_cat18, cities) -> codes to keep. An unknown dimension id is rejected upstream (400) and reported as invalid_input; an unknown code yields not_found. |
| `lang` | string | No | Lang. |
| `since` | string | No | sinceTimePeriod: first period to include. Pattern: ^[0-9]{4}(-(S[12]/Q[1-4]/[0-9]{2}))?$. |
| `time` | array<string> | No | Exact periods to keep (2024, 2025-S1, 2026-Q1, 2026-07). |
| `until` | string | No | untilTimePeriod: last period to include. Pattern: ^[0-9]{4}(-(S[12]/Q[1-4]/[0-9]{2}))?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": "prc_colc_ppptot",
  "dimensions": [
    {
      "codes": [
        {
          "code": "S",
          "label": "Half-yearly, semesterly"
        }
      ],
      "id": "freq",
      "label": "Time frequency"
    }
  ],
  "lang": "en",
  "observation_count": 1262,
  "observations": [
    {
      "key": {
        "coicop": "TOTAL",
        "freq": "S",
        "geo": "BE_CAP",
        "unit": "INX"
      },
      "status": null,
      "time": "2010-S2",
      "value": 1
    }
  ],
  "observed_at_ms": 1797196898619,
  "source_url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_colc_ppptot?lang=en",
  "title": "Purchasing Power Parities in the European Union (Duty stations) - index (Brussels = 1)",
  "updated": "2026-12-01T23:00:00+0100"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | The Eurostat dataset or table code that was queried. |
| `title` | Human-readable title describing the dataset contents. |
| `updated` | The dataset's last update timestamp in ISO 8601 format with timezone offset. |
| `dimensions[].id` | The identifier of a dimension used in the dataset, such as freq, unit, or coicop. |
| `dimensions[].codes[]` | Allowed or active dimension codes and their descriptive text labels. |
| `observation_count` | Total count of individual cell observations returned in the current response. |
| `observations[].key` | Key-value mapping of dimension identifiers to their active codes for a specific observation. |
| `observations[].time` | The reporting time period for the observation, formatted as a year, semester, quarter, or month. |
| `observations[].value` | The numeric measurement value for the observation cell. |
| `observations[].status` | The Eurostat observation status flag, or null when the figure has standard validity without flags. |

### Notes

- Use [Eurostat Get Dataset](/apis/eurostat/get-dataset) to inspect available dimension IDs and codes before constructing the filters object.
- Time values must follow Eurostat period formatting: four-digit years (such as 2024), semesters (2025-S1), quarters (2026-Q1), or months (2026-07).
- Unknown dimension IDs return a 400 validation error, unknown dimension codes return not found, and queries returning excessively large cubes fail with upstream 413 errors requiring narrower filters.
- For specialized metrics, [Eurostat Price Level Indices](/apis/eurostat/price-level-indices) and [Eurostat City Price Parities](/apis/eurostat/city-price-parities) offer simpler typed interfaces.
- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/query-data.json`](../../../catalog/models/eurostat/query-data.json) · Store page: https://www.sandbase.ai/model/eurostat/query-data
