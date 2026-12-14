# Eurostat Get Dataset API: pricing, parameters and code examples

`eurostat/get-dataset` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_datasets, to learn which dimensions and codes a dataset accepts before calling query_data.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/get-dataset", "code": "prc_colc_ppptot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/get-dataset', {'code': 'prc_colc_ppptot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/get-dataset", {
  "code": "prc_colc_ppptot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/get-dataset", sandbase.Params{
	"code": "prc_colc_ppptot",
})
```

Same call via the path form: `POST /v1/api/eurostat/get-dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string | yes | Dataset or table code such as prc_ppp_ind_1, tec00120, prc_colc_ppptot (case-insensitive). Pattern: ^[A-Za-z0-9_]{1,64}$.  |
| `lang` | string |  | Lang.  |
| `max_codes` | number |  | Cap on codes listed per dimension; codes_truncated says when a dimension has more.  |

## Details

Returns the metadata card, structure definitions, and allowed dimension values for a single Eurostat dataset or table code. It requires the dataset code and optionally accepts a language preference and a limit on the number of codes returned per dimension.

### Use cases

- Inspect allowed dimension codes before building filtering parameters for [eurostat/query-data](/apis/eurostat/query-data).
- Display dataset descriptive information, such as titles and update dates, discovered via [eurostat/search-datasets](/apis/eurostat/search-datasets).
- Check the available historical date range using the oldest and latest observed reporting periods.
- Retrieve the direct link to the official European Statistical System Metadata Structure (ESMS) report for methodology verification.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/get-dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"code": "prc_colc_ppptot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | Yes | Dataset or table code such as prc_ppp_ind_1, tec00120, prc_colc_ppptot (case-insensitive). Pattern: ^[A-Za-z0-9_]{1,64}$. |
| `lang` | string | No | Lang. |
| `max_codes` | number | No | Cap on codes listed per dimension; codes_truncated says when a dimension has more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": "prc_colc_ppptot",
  "created": "2017-05-15T16:47:53+0200",
  "data_structure": {
    "id": "PRC_COLC_PPPTOT",
    "version": "37.0"
  },
  "dimensions": [
    {
      "codes": [
        {
          "code": "S",
          "label": "Half-yearly, semesterly"
        }
      ],
      "codes_truncated": false,
      "count": 1,
      "id": "freq",
      "label": "Time frequency"
    }
  ],
  "doi": "10.2908/PRC_COLC_PPPTOT",
  "lang": "en",
  "metadata_url": "https://ec.europa.eu/eurostat/cache/metadata/en/prc_colc_tot_esms.htm",
  "object_type": "DATASET",
  "obs_count": 1262,
  "observed_at_ms": 1797196896271,
  "period_latest": "2026-S2",
  "period_oldest": "2010-S2",
  "source_urls": {
    "card": "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/dataflow/ESTAT/prc_colc_ppptot?format=JSON&lang=en",
    "dimensions": "https://ec.europa.eu/eurostat/databrowser-backend/api/card/1.0/LIVE/json/en/prc_colc_ppptot/dimensions?stub=false&filtered=true"
  },
  "title": "Purchasing Power Parities in the European Union (Duty stations) - index (Brussels = 1)",
  "update_data": "2026-11-05T23:00:00+0100",
  "update_structure": "2026-12-01T23:00:00+0100",
  "url": "https://ec.europa.eu/eurostat/databrowser/view/prc_colc_ppptot/default/table?lang=en"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | The unique Eurostat dataset or table identifier. |
| `title` | The full title describing the dataset in the requested language. |
| `obs_count` | The total count of observations currently available in this dataset. |
| `period_oldest` | The earliest time period present in the dataset, formatted according to the dataset's reporting frequency (for example, '2010-S2'). |
| `period_latest` | The most recent time period present in the dataset (for example, '2026-S2'). |
| `metadata_url` | Direct URL linking to the European Statistical System Metadata Structure (ESMS) documentation. |
| `dimensions[].id` | The identifier of the dimension used for querying, such as 'freq', 'unit', or 'coicop'. |
| `dimensions[].codes[].code` | The specific value code accepted by the dimension. |
| `dimensions[].codes[].label` | The human-readable label describing the specific dimension code. |
| `dimensions[].codes_truncated` | A boolean indicating whether the returned list of codes was limited by the 'max_codes' parameter. |

### Notes

- The dataset 'code' is case-insensitive and must match the pattern ^[A-Za-z0-9_]{1,64}$.
- Use 'max_codes' to limit the returned codes per dimension; check 'dimensions[].codes_truncated' to see if any codes were excluded by that limit.
- Use this API after discovering datasets via [eurostat/search-datasets](/apis/eurostat/search-datasets) to gather parameters for [eurostat/query-data](/apis/eurostat/query-data).
- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/get-dataset.json`](../../../catalog/models/eurostat/get-dataset.json) · Store page: https://www.sandbase.ai/model/eurostat/get-dataset
