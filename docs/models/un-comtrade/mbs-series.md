# UN Comtrade Mbs Series API: pricing, parameters and code examples

`un-comtrade/mbs-series` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Headline total imports/exports of a country over time (back to 1946) in one call, rather than summing commodity rows; or the exchange-rate conversion factors behind them.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/mbs-series", "country_code": "156"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/mbs-series', {'country_code': '156'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/mbs-series", {
  "country_code": "156"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/mbs-series", sandbase.Params{
	"country_code": "156",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/mbs-series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | string |  | Reference year(s), comma-separated; omit for every year. Pattern: ^\d{4}(,\d{4})*$.  |
| `period` | string |  | Period(s) YYYY or YYYYMM, comma-separated. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$.  |
| `table_type` | string |  | Restrict to one MBS table.  |
| `period_type` | string |  | Restrict to annual, quarterly or monthly observations.  |
| `series_type` | string |  | Table.frequency.measure.currency: T35 total trade value in USD, T38 conversion factors; A annual, Q quarterly, M monthly.  |
| `country_code` | string | yes | UN M49 country code(s), comma-separated. Pattern: ^\d{1,4}(,\d{1,4})*$.  |

## Details

Monthly Bulletin of Statistics trade time series (GET /public/v1/getMBS): Table 35 total trade value (annual, quarterly or monthly, USD millions) and Table 38 conversion factors, for one or more countries.

### When to use

Headline total imports/exports of a country over time (back to 1946) in one call, rather than summing commodity rows; or the exchange-rate conversion factors behind them.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/mbs-series" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country_code": "156"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country_code` | string | Yes | UN M49 country code(s), comma-separated. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `period` | string | No | Period(s) YYYY or YYYYMM, comma-separated. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$. |
| `period_type` | string | No | Restrict to annual, quarterly or monthly observations. |
| `series_type` | string | No | Table.frequency.measure.currency: T35 total trade value in USD, T38 conversion factors; A annual, Q quarterly, M monthly. |
| `table_type` | string | No | Restrict to one MBS table. |
| `year` | string | No | Reference year(s), comma-separated; omit for every year. Pattern: ^\d{4}(,\d{4})*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 160,
  "observations": [
    {
      "base_year": null,
      "commodity_group_code": "1",
      "commodity_group_name": "Total",
      "country_code": 156,
      "country_name": "China",
      "currency_type": "$",
      "estimation_type": "A",
      "estimation_type_desc": "Actual",
      "partner_country_code": 0,
      "partner_country_name": "World",
      "period": "197952",
      "period_in_date": "01/01/1979",
      "period_type": "A",
      "series_type": "T35.A.V.$",
      "table_type": "T35",
      "table_type_desc": "Total trade - value",
      "trade_flow": "M",
      "trade_flow_desc": "Imports",
      "value": 15620.6,
      "value_type": "V",
      "value_unit": "M",
      "year": 1979
    }
  ],
  "observed_at_ms": 1797167777752,
  "request": {
    "country_code": "156",
    "period": null,
    "period_type": null,
    "series_type": "T35.A.V.$",
    "table_type": null,
    "year": null
  },
  "source_url": "https://comtradeapi.un.org/public/v1/getMBS?series_type=T35.A.V.%24&country_code=156"
}
```

### Notes

- Data comes from UN Comtrade through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/mbs-series.json`](../../../catalog/models/un-comtrade/mbs-series.json) · Store page: https://www.sandbase.ai/model/un-comtrade/mbs-series
