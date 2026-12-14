# CourtListener Opinions Search Opinions API: pricing, parameters and code examples

`courtlistener/opinions-search-opinions` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search published case law (opinions) from federal and state courts on CourtListener by full text, citation, case name, judge, docket number, court and filing date.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/opinions-search-opinions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('courtlistener/opinions-search-opinions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("courtlistener/opinions-search-opinions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "courtlistener/opinions-search-opinions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/courtlistener/opinions-search-opinions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `court` | array |  | CourtListener court ids (not jurisdiction or state names) to restrict the search to, e.g. scotus, ca9, nysd, cal, calctapp, ny, nyappdiv, tex, texapp, fla. An unknown id such as texas, tx or ca matches nothing and…  |
| `judge` | string |  | Judge.  |
| `query` | string |  | Full-text query. Supports CourtListener operators: quoted phrases, AND/OR/NOT, fielded clauses such as citation:("410 U.S. 113") or cites:(cluster_id). Quote a statute to find opinions citing it, e.g. "42 U.S.C. § 1983".  |
| `cursor` | string |  | Not served keyless: the feeds have no further pages, so any cursor fails with a non-retryable upstream_blocked error.  |
| `citation` | string |  | Reporter citation, e.g. 410 U.S. 113.  |
| `cited_gt` | number |  | Only clusters cited more than this many times.  |
| `order_by` | string |  | Keyless feeds always return the newest matches first. score desc (default) and dateFiled desc are accepted; other orders need a CourtListener API token and fail with a non-retryable upstream_blocked error.  |
| `case_name` | string |  | Case name.  |
| `filed_after` | string |  | Earliest filing date, inclusive (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `filed_before` | string |  | Latest filing date, inclusive (YYYY-MM-DD). Use the same date as filed_after for a single day. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `docket_number` | string |  | Docket number.  |
| `include_unpublished` | boolean |  | Also return unpublished opinions (CourtListener returns published only by default).  |

## Details

Search published case law (opinions) from federal and state courts on CourtListener by full text, citation, case name, judge, docket number, court and filing date. Keyless: returns the newest 20 matching opinion clusters by filing date with cluster id, case name, court, date filed, a text snippet and the opinion page link; citations, cite counts and further pages need a CourtListener API token.

### When to use

Search published case law (opinions) from federal and state courts on CourtListener by full text, citation, case name, judge, docket number, court and filing date. Keyless: returns the newest 20 matching opinion clusters by filing date with cluster id, case name, court, date filed, a text snippet and the opinion page link; citations, cite counts and further pages need a CourtListener API token.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/opinions-search-opinions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `case_name` | string | No | Case name. |
| `citation` | string | No | Reporter citation, e.g. 410 U.S. 113. |
| `cited_gt` | number | No | Only clusters cited more than this many times. |
| `court` | array<string> | No | CourtListener court ids (not jurisdiction or state names) to restrict the search to, e.g. scotus, ca9, nysd, cal, calctapp, ny, nyappdiv, tex, texapp, fla. An unknown id such as texas, tx or ca matches nothing and returns zero results. List every court you need: ny does not include nyappdiv. Use the courts function to find ids (jurisdiction S / SA are state supreme and appellate courts). |
| `cursor` | string | No | Not served keyless: the feeds have no further pages, so any cursor fails with a non-retryable upstream_blocked error. |
| `docket_number` | string | No | Docket number. |
| `filed_after` | string | No | Earliest filing date, inclusive (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `filed_before` | string | No | Latest filing date, inclusive (YYYY-MM-DD). Use the same date as filed_after for a single day. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `include_unpublished` | boolean | No | Also return unpublished opinions (CourtListener returns published only by default). |
| `judge` | string | No | Judge. |
| `order_by` | string | No | Keyless feeds always return the newest matches first. score desc (default) and dateFiled desc are accepted; other orders need a CourtListener API token and fail with a non-retryable upstream_blocked error. |
| `query` | string | No | Full-text query. Supports CourtListener operators: quoted phrases, AND/OR/NOT, fielded clauses such as citation:("410 U.S. 113") or cites:(cluster_id). Quote a statute to find opinions citing it, e.g. "42 U.S.C. § 1983". |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "count_approximate": true,
  "next_cursor": null,
  "observed_at_ms": 1793628589000,
  "previous_cursor": null,
  "results": [
    {
      "attorney": null,
      "case_name": "1 Community Compact v. City of Fresno",
      "case_name_full": null,
      "citations": [],
      "cite_count": null,
      "cluster_id": 10954924,
      "court": "California Court of Appeal",
      "court_citation_string": null,
      "court_id": null,
      "date_argued": null,
      "date_filed": "2026-08-21",
      "docket_id": null,
      "docket_number": null,
      "judge": null,
      "lexis_citation": null,
      "nature_of_suit": null,
      "neutral_citation": null,
      "opinions": [],
      "panel_names": [],
      "posture": null,
      "scdb_id": null,
      "snippet": "Constitutions and City’s liability therefor (42 U.S.C. § 1983); (4) waste of public funds (Code Civ. Proc",
      "source_url": "https://www.courtlistener.com/opinion/10954924/1-community-compact-v-city-of-fresno/",
      "status": null,
      "syllabus": null
    }
  ],
  "returned": 20,
  "source_url": "https://www.courtlistener.com/feed/search/?type=o&q=%2242+U.S.C.+%C2%A7+1983%22&court=cal+calctapp"
}
```

### Notes

- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/opinions-search-opinions.json`](../../../catalog/models/courtlistener/opinions-search-opinions.json) · Store page: https://www.sandbase.ai/model/courtlistener/opinions-search-opinions
