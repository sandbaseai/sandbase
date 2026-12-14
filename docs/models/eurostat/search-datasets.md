# Eurostat Search Datasets API: pricing, parameters and code examples

`eurostat/search-datasets` · data API · Eurostat · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find a dataset code (for example 'price level indices' -> prc_ppp_ind_1, tec00120) before calling get_dataset or query_data.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eurostat/search-datasets", "query": "price level indices"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eurostat/search-datasets', {'query': 'price level indices'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eurostat/search-datasets", {
  "query": "price level indices"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eurostat/search-datasets", sandbase.Params{
	"query": "price level indices",
})
```

Same call via the path form: `POST /v1/api/eurostat/search-datasets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lang` | string |  | Language of the titles.  |
| `limit` | number |  | Limit.  |
| `query` | string | yes | Keywords; every whitespace-separated term must appear (case-insensitive) in the title or the code.  |
| `continuation` | string |  | Cursor from a previous page's meta.page.next_cursor.  |

## Details

This API searches Eurostat's catalogue of tables and datasets using keyword matching against dataset titles and codes. It requires a search query string and supports optional parameters for title language, result limits, and cursor-based pagination. The response returns dataset metadata including dataset codes, theme hierarchies, observation ranges, and web links.

### Use cases

- Locate specific Eurostat dataset codes by statistical topic before querying their values.
- Find datasets that cover a specific historical observation range or have recent updates.
- Retrieve direct Eurostat Data Browser URLs for manual data inspection.
- Discover statistical tables classified under specific thematic taxonomy paths.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eurostat/search-datasets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "price level indices"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Cursor from a previous page's meta.page.next_cursor. |
| `lang` | string | No | Language of the titles. |
| `limit` | number | No | Limit. |
| `query` | string | Yes | Keywords; every whitespace-separated term must appear (case-insensitive) in the title or the code. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "datasets": [
    {
      "code": "prc_ppp_ind_1",
      "data_end": "2025",
      "data_start": "1995",
      "last_structure_change": "2026-03-25",
      "last_update": "2026-07-09",
      "theme_path": [
        "Database by themes"
      ],
      "title": "Purchasing power parities, price level indices, nominal and real expenditures by analytical categories - based on COICOP 2018",
      "type": "dataset",
      "url": "https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind_1/default/table?lang=en",
      "values": 154743
    }
  ],
  "lang": "en",
  "observed_at_ms": 1797196899798,
  "query": "price level indices",
  "source_url": "https://ec.europa.eu/eurostat/api/dissemination/catalogue/toc/txt?lang=en",
  "total_matches": 3
}
```

### Response fields

| Field | Meaning |
|---|---|
| `datasets[].code` | The unique identifier for the Eurostat dataset or table, used in subsequent API calls. |
| `datasets[].title` | The descriptive title of the dataset in the requested language. |
| `datasets[].type` | The entry format classification, such as 'dataset' or 'table'. |
| `datasets[].data_start` | The earliest year covered by the dataset as a four-digit year string. |
| `datasets[].data_end` | The latest year covered by the dataset as a four-digit year string. |
| `datasets[].last_update` | The date when the dataset contents were last updated, formatted as YYYY-MM-DD. |
| `datasets[].theme_path[]` | The hierarchical navigation path of thematic folders categorizing the dataset. |
| `datasets[].url` | The direct web address to open the table in Eurostat's online Data Browser. |
| `total_matches` | The total number of datasets matching the search criteria across the full catalogue. |

### Notes

- Keywords in the query parameter are split by whitespace and evaluated case-insensitively; all terms must appear in either the title or the code.
- Pagination is handled by passing cursor strings from previous responses into the continuation parameter alongside limit.
- Obtained dataset codes can be passed directly to [eurostat/get-dataset](/apis/eurostat/get-dataset) or [eurostat/query-data](/apis/eurostat/query-data) to access table data and structures.
- Data comes from Eurostat and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eurostat/search-datasets.json`](../../../catalog/models/eurostat/search-datasets.json) · Store page: https://www.sandbase.ai/model/eurostat/search-datasets
