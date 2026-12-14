# UN Comtrade Data Availability API: pricing, parameters and code examples

`un-comtrade/data-availability` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before pulling data: which years/months exist for a reporter, how many records each dataset has, when it was first and last released, which HS edition it uses.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API checks data availability in UN Comtrade for specific reporting countries, trade types, product classifications, and periods. It returns a catalog of published datasets alongside metadata including record counts, specific HS editions, and release dates. Requests require at least a reporter code, with optional parameters to filter by frequency, period, and trade classification.

### Use cases

- Verify which annual or monthly periods are available for a country before making bulk data download requests.
- Retrieve the exact dataset_code needed to fetch detailed metadata via the dataset-metadata endpoint.
- Determine which specific Harmonized System (HS) edition a country used for reporting in a given year.
- Assess the expected volume of trade records for capacity planning before querying the main trade data endpoints.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of available dataset records matching the query parameters. |
| `datasets[].dataset_code` | Unique numeric string identifier for the dataset, used to query dataset-specific metadata. |
| `datasets[].classification_code` | The specific commodity or service classification code used for the published data, such as H0 for the original 1992 HS edition. |
| `datasets[].period` | The reporting time period covered by the dataset, formatted as YYYY for annual data or YYYYMM for monthly data. |
| `datasets[].reporter_code` | The UN M49 numeric country code for the reporting country or territory. |
| `datasets[].reporter_desc` | The plain text name of the reporting country or territory. |
| `datasets[].total_records` | The total count of trade data rows contained within this specific dataset. |
| `datasets[].first_released` | ISO 8601 timestamp indicating when the dataset was initially published by UN Comtrade. |
| `datasets[].last_released` | ISO 8601 timestamp indicating the most recent date and time the dataset was updated. |
| `datasets[].is_original_classification` | Boolean indicating whether the data is presented in the original classification submitted by the reporter rather than a converted standard. |

### Notes

- An empty `datasets` list is a valid response indicating that no trade data has been published for the specified reporter and criteria.
- Reporter codes use UN M49 numeric identifiers, which can be found using the [un-comtrade/reference-codes](/apis/un-comtrade/reference-codes) API.
- Set `tariffline` to `true` to search the tariffline catalog instead of standard aggregated datasets before querying [un-comtrade/tariffline-data](/apis/un-comtrade/tariffline-data).
- Dataset identifiers returned in `datasets[].dataset_code` can be passed to [un-comtrade/dataset-metadata](/apis/un-comtrade/dataset-metadata) for deeper file-level attributes.
- Data comes from UN Comtrade and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/data-availability.json`](../../../catalog/models/un-comtrade/data-availability.json) · Store page: https://www.sandbase.ai/model/un-comtrade/data-availability
