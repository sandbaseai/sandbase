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

This API searches published and unpublished court opinions across federal and state courts on CourtListener. Queries accept parameters including full-text keywords, party names, reporter citations, court identifiers, and filing date ranges. It returns the 20 most recent matching opinion clusters with metadata, excerpt snippets, and canonical opinion links.

### Use cases

- Find recent federal or state appellate decisions referencing a specific statute or case citation.
- Monitor newly filed opinions from a specific court such as the U.S. Supreme Court.
- Retrieve opinion cluster IDs and summary excerpts matching a named party or legal dispute.
- Filter court opinions authored by or argued before a specific judge within a set date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/opinions-search-opinions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"court": ["scotus"]}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "count_approximate": true,
  "next_cursor": null,
  "observed_at_ms": 1797262492413,
  "previous_cursor": null,
  "results": [
    {
      "attorney": null,
      "case_name": "Salazar v. Paramount Global",
      "case_name_full": null,
      "citations": [],
      "cite_count": null,
      "cluster_id": 11423500,
      "court": "Supreme Court of the United States",
      "court_citation_string": null,
      "court_id": null,
      "date_argued": null,
      "date_filed": "2026-12-09",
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
      "snippet": "(Slip Opinion) OCTOBER TERM, 2026 1 Syllabus NOTE: Where it is feasible, a syllabus (headnote) will be released, as is being done in connection with this cas...",
      "source_url": "https://www.courtlistener.com/opinion/11423500/salazar-v-paramount-global/",
      "status": null,
      "syllabus": null
    }
  ],
  "returned": 20,
  "source_url": "https://www.courtlistener.com/feed/search/?type=o&court=scotus"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Estimated total number of matching opinion clusters found across the search. |
| `count_approximate` | Boolean flag indicating whether the reported match count is an approximation. |
| `results[].cluster_id` | Unique integer identifier for the opinion cluster on CourtListener. |
| `results[].case_name` | Short title or caption of the legal case as a string. |
| `results[].court` | Full display name of the court that issued the opinion. |
| `results[].date_filed` | Filing date of the opinion formatted as YYYY-MM-DD. |
| `results[].snippet` | Plain text excerpt from the opinion matching the search query or headnote. |
| `results[].source_url` | Direct URL to view the full opinion cluster on CourtListener. |
| `returned` | Integer count of opinion cluster records included in this response array. |

### Notes

- Court filters must use exact CourtListener IDs (such as scotus or ca9) rather than state abbreviations or full names; use [courtlistener/courts-courts](/apis/courtlistener/courts-courts) to look up valid identifiers.
- Filing date filters (filed_after and filed_before) require the YYYY-MM-DD format.
- Keyless searches return up to 20 results sorted by newest matches first; cursor pagination and alternative sort orders are not supported without an authenticated token.
- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/opinions-search-opinions.json`](../../../catalog/models/courtlistener/opinions-search-opinions.json) · Store page: https://www.sandbase.ai/model/courtlistener/opinions-search-opinions
