# EUR-Lex Law Search API: pricing, parameters and code examples

`eur-lex/law-search` · data API · EUR-Lex · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find EU documents whose English title contains every word of `query` (Cellar full-text index over titles, not body text), optionally restricted to regulations/directives/decisions, a CELEX sector (legislation by…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eur-lex/law-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eur-lex/law-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eur-lex/law-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eur-lex/law-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eur-lex/law-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted EUR-Lex search URL (https://eur-lex.europa.eu/search.html?...&text=<words>) instead of `query`; its `text` words become the title query. Saved (`qid`-only) and advanced searches are not replayable.  |
| `type` | string |  | Type.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Words that must all appear in the title.  |
| `offset` | number |  | Offset.  |
| `sector` | string |  | Sector.  |
| `year_to` | number |  | Year to.  |
| `year_from` | number |  | Year from.  |

## Details

This API searches EUR-Lex documents whose English titles contain all specified query terms. It accepts keywords or an existing EUR-Lex search URL, with optional filters for document type, CELEX sector, and publication year range. It returns a paginated list of matching acts with their CELEX numbers, titles, publication dates, and official URLs sorted newest first.

### Use cases

- Locate recent EU regulations or directives addressing specific technologies like artificial intelligence.
- Track legislative proposals and council decisions within a specific date range by title keywords.
- Extract CELEX identifiers to fetch full legislative texts using downstream endpoints.
- Replay existing EUR-Lex portal search URLs programmatically to retrieve structured metadata.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eur-lex/law-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "artificial intelligence"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |
| `query` | string | No | Words that must all appear in the title. |
| `sector` | string | No | Sector. |
| `type` | string | No | Type. |
| `url` | string | No | Pasted EUR-Lex search URL (https://eur-lex.europa.eu/search.html?...&text=<words>) instead of `query`; its `text` words become the title query. Saved (`qid`-only) and advanced searches are not replayable. |
| `year_from` | number | No | Year from. |
| `year_to` | number | No | Year to. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 13,
  "limit": 20,
  "next_offset": null,
  "observed_at_ms": 1797262392858,
  "offset": 0,
  "query": {
    "sector": "legislation",
    "terms": [
      "artificial"
    ],
    "type": "any",
    "year_from": null,
    "year_to": null
  },
  "records": [
    {
      "celex": "32026R1744",
      "cellar_uri": "http://publications.europa.eu/resource/cellar/b459c07f-86fb-11f1-bf5e-01aa75ed71a1",
      "date_document": "2026-07-08",
      "date_end_of_validity": null,
      "eli": "http://data.europa.eu/eli/reg/2026/1744/oj",
      "in_force": true,
      "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32026R1744",
      "title": "Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230...",
      "type": "regulation",
      "type_code": "REG"
    }
  ],
  "source_url": "https://eur-lex.europa.eu/search.html?scope=EURLEX&type=quick&lang=en&text=artificial+intelligence"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of documents matching the search criteria. |
| `limit` | The maximum number of records requested per page. |
| `offset` | The zero-based index of the first record returned in the current page. |
| `next_offset` | The offset value to retrieve the next page of results, or null if no further records remain. |
| `records[].celex` | The unique CELEX identifier of the document, such as '32026R1744'. |
| `records[].title` | The full official title of the legal act in English. |
| `records[].date_document` | The formal adoption or signing date of the document in YYYY-MM-DD format. |
| `records[].in_force` | Boolean flag indicating whether the act is currently in force, or null if not applicable. |
| `records[].type` | The normalized act type classification, such as 'regulation' or 'decision', or null if unclassified. |
| `records[].source_url` | The direct web URL to view the act on the official EUR-Lex portal. |

### Notes

- The query searches strictly across English document titles in the Cellar full-text index rather than the document body.
- Pagination is handled via `offset` and `limit`, with `next_offset` returning `null` when the final page is reached.
- You can pass a raw EUR-Lex search URL via the `url` parameter instead of `query`, provided it uses text terms rather than saved `qid` queries.
- To retrieve the complete text of any discovered document using its CELEX identifier, query [eur-lex/law-act-text](/apis/eur-lex/law-act-text).
- Data comes from EUR-Lex and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eur-lex/law-search.json`](../../../catalog/models/eur-lex/law-search.json) · Store page: https://www.sandbase.ai/model/eur-lex/law-search
