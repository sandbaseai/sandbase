# UN Comtrade Data Availability API: pricing, parameters and code examples

`un-comtrade/data-availability` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Before pulling data: which years/months exist for a reporter, how many records each dataset has, when it was first and last released, which HS edition it uses.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/data-availability", "reporter_code": "156"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/data-availability', {'reporter_code': '156'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/data-availability", {
  "reporter_code": "156"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/data-availability", sandbase.Params{
	"reporter_code": "156",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/data-availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string |  | Period(s) YYYY or YYYYMM, comma-separated; omit for every period. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$.  |
| `freq_code` | string |  | Frequency: A annual (period YYYY), M monthly (period YYYYMM).  |
| `type_code` | string |  | Type of trade: C commodities (goods), S services.  |
| `tariffline` | boolean |  | Query the tariffline dataset catalogue instead of the standard one.  |
| `reporter_code` | string | yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `classification` | string |  | Product classification in the URL path: HS (as reported, any HS edition), H0-H6 (a specific HS edition), S1-S4 (SITC), BE/BE5 (BEC), EB/EB10/EB02/EBS (EBOPS, services).  |

## Details

Which datasets UN Comtrade holds for a reporter, frequency, classification and period(s), with record counts, the HS edition actually reported and release dates (GET /public/v1/getDA or, with tariffline=true, /public/v1/getDATariffline). An empty list is a legitimate answer: nothing published for that selection.

### When to use

Before pulling data: which years/months exist for a reporter, how many records each dataset has, when it was first and last released, which HS edition it uses. Also to resolve dataset_code values for dataset_metadata.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/data-availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"reporter_code": "156"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `classification` | string | No | Product classification in the URL path: HS (as reported, any HS edition), H0-H6 (a specific HS edition), S1-S4 (SITC), BE/BE5 (BEC), EB/EB10/EB02/EBS (EBOPS, services). |
| `freq_code` | string | No | Frequency: A annual (period YYYY), M monthly (period YYYYMM). |
| `period` | string | No | Period(s) YYYY or YYYYMM, comma-separated; omit for every period. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$. |
| `reporter_code` | string | Yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `tariffline` | boolean | No | Query the tariffline dataset catalogue instead of the standard one. |
| `type_code` | string | No | Type of trade: C commodities (goods), S services. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 34,
  "datasets": [
    {
      "classification_code": "H0",
      "dataset_code": "20156199201052100",
      "first_released": "2005-12-30T10:28:08.3133333",
      "freq_code": "A",
      "is_original_classification": true,
      "last_released": "2005-12-30T10:28:08.3133333",
      "length_cmd_code": null,
      "period": "1992",
      "reporter_code": 156,
      "reporter_desc": "China",
      "reporter_iso": "CHN",
      "total_records": 226356,
      "type_code": "C"
    }
  ],
  "observed_at_ms": 1797167776738,
  "request": {
    "classification": "HS",
    "freq_code": "A",
    "period": null,
    "reporter_code": "156",
    "type_code": "C"
  },
  "source_url": "https://comtradeapi.un.org/public/v1/getDA/C/A/HS?reporterCode=156"
}
```

### Notes

- Data comes from UN Comtrade through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/data-availability.json`](../../../catalog/models/un-comtrade/data-availability.json) · Store page: https://www.sandbase.ai/model/un-comtrade/data-availability
