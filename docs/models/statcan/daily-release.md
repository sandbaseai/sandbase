# Statistics Canada Daily Release API: pricing, parameters and code examples

`statcan/daily-release` · data API · Statistics Canada · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read or cite a StatCan release (CPI, Labour Force Survey, GDP) as published, and to find the tables behind it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "statcan/daily-release"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('statcan/daily-release', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("statcan/daily-release", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "statcan/daily-release", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/statcan/daily-release` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A Daily article URL, e.g. https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-eng.htm.  |
| `date` | string |  | Release day, YYYY-MM-DD, instead of url. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `letter` | string |  | Which release of that day (a is the first). Pattern: ^[a-zA-Z]$.  |

## Details

This API retrieves a single publication from The Daily, Statistics Canada's official release bulletin. Requests accept either a direct article URL or a publication date paired with an article sequence letter. The response provides the full article text, key headline indicators, and cross-references to underlying data tables.

### Use cases

- Ingesting scheduled economic releases such as the Consumer Price Index, Labour Force Survey, or GDP reports as soon as they are published.
- Extracting headline figures, percentage changes, and reference periods from summary indicator cards.
- Discovering and resolving the specific Statistics Canada data tables cited in an official announcement.
- Linking historical or recurring news releases to their corresponding official PDF reports and prior editions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/statcan/daily-release" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-eng.htm"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Release day, YYYY-MM-DD, instead of url. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `letter` | string | No | Which release of that day (a is the first). Pattern: ^[a-zA-Z]$. |
| `url` | string | No | A Daily article URL, e.g. https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-eng.htm. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Source: Statistics Canada. Reproduced and distributed on an \"as is\" basis under the Statistics Canada Open Licence.",
  "indicators": [
    {
      "change": "0.1%",
      "change_basis": "monthly change",
      "change_direction": "increase",
      "label": "Total investment in building construction",
      "reference_period": "August 2026",
      "source_tables": [
        {
          "product_id": 34100293,
          "table_id": "34-10-0293-01",
          "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3410029301"
        }
      ],
      "value": "$23.5 billion"
    }
  ],
  "observed_at_ms": 1797263095284,
  "pdf_url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-eng.pdf",
  "previous_release_url": "https://www150.statcan.gc.ca/n1/daily-quotidien/260921/dq260921b-eng.htm",
  "release_date": "2026-10-21",
  "source_url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-eng.htm",
  "tables": [
    {
      "product_id": 34100293,
      "table_id": "34-10-0293-01",
      "url": "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3410029301"
    }
  ],
  "tables_page_url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-cansim-eng.htm",
  "text": "The total value of investment in building construction edged up $25.1 million (+0.1%) to $23.5 billion in August. An increase in the non-residential sector (...",
  "title": "Investment in building construction, August 2026",
  "url": "https://www150.statcan.gc.ca/n1/daily-quotidien/261021/dq261021a-eng.htm"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The official headline title of the release. |
| `release_date` | The publication date of the article in YYYY-MM-DD format. |
| `text` | The body text of the article with section headings marked with ## and notes to readers included. |
| `indicators[].label` | The name or description of the headline metric featured in the release. |
| `indicators[].change` | The magnitude of change recorded for the indicator, such as a percentage or numeric delta. |
| `indicators[].change_basis` | The time frame or comparison standard for the change, such as 'monthly change'. |
| `tables[].table_id` | The hyphenated Statistics Canada table identifier, such as '34-10-0293-01'. |
| `tables[].product_id` | The numeric product identifier corresponding to the cited table. |
| `pdf_url` | The direct web address to download the PDF edition of the release. |

### Notes

- Provide either an article 'url' or both 'date' (YYYY-MM-DD) and 'letter' (a single character such as 'a' representing the day's release sequence).
- If an article matching the specified parameters does not exist, the API returns a not_found error.
- To list article letters and URLs available on a given date, query [statcan/daily-releases](/apis/statcan/daily-releases).
- To extract raw data series from the table IDs found in 'tables', use [statcan/table-data](/apis/statcan/table-data).
- Data comes from Statistics Canada and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/statcan/daily-release.json`](../../../catalog/models/statcan/daily-release.json) · Store page: https://www.sandbase.ai/model/statcan/daily-release
