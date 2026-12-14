# EUR-Lex Law Official Journal API: pricing, parameters and code examples

`eur-lex/law-official-journal` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Acts published in the Official Journal of the EU on one date (the EUR-Lex OJ daily view), from Cellar: CELEX, series (L or C), act-by-act OJ reference, title, ELI and EUR-Lex link, with offset pagination.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-official-journal"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-official-journal', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-official-journal", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-official-journal", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-official-journal` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted Official Journal URL instead of date/series: https://eur-lex.europa.eu/oj/daily-view/<L\|C>-series/default.html?ojDate=DDMMYYYY, or oj/direct-access.html (today).  |
| `date` | string |  | Publication date YYYY-MM-DD (default today, UTC). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `series` | string |  | L = legislation, C = information and notices.  |
| `language` | string |  | ISO 639-1 code of an official EU language for titles.  |

## Details

This API retrieves legal acts published in the Official Journal of the European Union for a designated publication date or EUR-Lex daily view URL. It returns metadata for each published item, including CELEX identifiers, journal series designations, titles, and EUR-Lex links. Queries accept a target date, series filter ('L' or 'C'), language preference, and pagination parameters.

### Use cases

- Monitoring daily releases of binding EU legislation published in the L series.
- Tracking official notices, announcements, and preparatory acts published in the C series.
- Extracting newly issued CELEX identifiers to trigger downstream legal text retrieval workflows.
- Checking specific historical dates to verify publication status and view official journal records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-official-journal" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Publication date YYYY-MM-DD (default today, UTC). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `language` | string | No | ISO 639-1 code of an official EU language for titles. |
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |
| `series` | string | No | L = legislation, C = information and notices. |
| `url` | string | No | Pasted Official Journal URL instead of date/series: https://eur-lex.europa.eu/oj/daily-view/<L/C>-series/default.html?ojDate=DDMMYYYY, or oj/direct-access.html (today). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 0,
  "date": "2026-12-13",
  "limit": 100,
  "next_offset": null,
  "observed_at_ms": 1797150552122,
  "offset": 0,
  "records": [],
  "series": "all",
  "source_url": "https://eur-lex.europa.eu/oj/daily-view/L-series/default.html?ojDate=13122026",
  "title_language": "en"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of records returned in the current response page. |
| `date` | The publication date of the Official Journal issue in YYYY-MM-DD format. |
| `limit` | The maximum number of records requested per response page. |
| `next_offset` | The offset integer to supply for fetching the next page of results, or null if no more items remain. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the query was processed. |
| `offset` | The zero-based record index where the current response page starts. |
| `records` | A list of acts and notices published in the selected Official Journal issue. |
| `series` | The Official Journal series queried, such as 'L', 'C', or 'all'. |
| `source_url` | The direct EUR-Lex web URL for the daily view corresponding to the query. |
| `title_language` | The ISO 639-1 language code applied to act titles in the response. |

### Notes

- The date parameter must follow the YYYY-MM-DD pattern; queries on weekends, official holidays, or dates without an issue return an empty records array.
- Pagination is handled via offset and limit parameters, with next_offset indicating whether additional items are available.
- You can inspect full metadata for retrieved CELEX IDs using [eur-lex/law-act](/apis/eur-lex/law-act) or fetch raw document contents using [eur-lex/law-act-text](/apis/eur-lex/law-act-text).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-official-journal.json`](../../../catalog/models/eur-lex/law-official-journal.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-official-journal
