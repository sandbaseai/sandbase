# Eurostat Query Data API: pricing, parameters and code examples

`eurostat/query-data` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Any dataset code from search_datasets once get_dataset has shown its dimensions and codes.

## Pricing

- **$0.01 per call** (USD)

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

Filtered data query on any Eurostat dataset through the statistics/1.0 JSON-stat endpoint. Filters are dimension id -> list of codes (OR within a dimension); time is sliced with time, since and until. The sparse JSON-stat cube is flattened into one observation per cell with the codes of every dimension, the value and the Eurostat status flag. Requests that are too large for a synchronous answer fail with upstream_error (413 ASYNCHRONOUS_RESPONSE): narrow the filters.

### When to use

Any dataset code from search_datasets once get_dataset has shown its dimensions and codes. For country price level indices or city purchasing power parities the typed wrappers are simpler.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": "prc_ppp_ind_1",
  "dimensions": [
    {
      "codes": [
        {
          "code": "A",
          "label": "Annual"
        }
      ],
      "id": "freq",
      "label": "Time frequency"
    }
  ],
  "lang": "en",
  "observation_count": 2,
  "observations": [
    {
      "key": {
        "freq": "A",
        "geo": "DE",
        "indic_ppp": "PLI_EU27_2020",
        "ppp_cat18": "A01"
      },
      "status": null,
      "time": "2024",
      "value": 109.3
    }
  ],
  "observed_at_ms": 1790272633140,
  "source_url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_ppp_ind_1?geo=DE&geo=FR&indic_ppp=PLI_EU27_2020&ppp_cat18=A01&time=2024&lang=en",
  "title": "Purchasing power parities, price level indices, nominal and real expenditures by analytical categories - based on COICOP 2018",
  "updated": "2026-07-09T23:00:00+0200"
}
```

### Notes

- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/query-data.json`](../../../catalog/models/eurostat/query-data.json) · Store page: https://www.sandbase.ai/model/eurostat/query-data
