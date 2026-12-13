# CourtListener Opinions Search Opinions API: pricing, parameters and code examples

`courtlistener/opinions-search-opinions` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search published case law (opinions) from federal and state courts on CourtListener by full text, citation, case name, judge, docket number, court and filing date.

## Pricing

- **$0.01 per call** (USD)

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

This endpoint searches published opinions across United States federal and state courts via CourtListener. Requests require at least one search filter, such as a full-text query, court ID, case name, judge, citation, or docket number. Matching responses provide up to 20 recent opinion clusters including filing dates, case titles, courts, text snippets, and links.

### Use cases

- Find court opinions citing a specific legal statute or prior landmark case.
- Retrieve recent decisions filed by a specific judge within a federal or state court.
- Track published opinions associated with a specific docket number or case name.
- Filter court rulings delivered within a specific jurisdiction and date range.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f534a196318d2dba4b9ced22a6d421115580f2d05bdfc9484aae5dfce97f7b5d",
      "capability": "opinions/search_opinions",
      "error": {
        "code": "missing_option",
        "message": "opinions/search_opinions requires one of query or court or case_name or judge or citation or docket_number.",
        "status": 400
      },
      "feedbackRef": "aFhoQhuiHvX",
      "feedbackToken": "v1.WyJmNTM0YTE5NjMxOGQyZGJhNGI5Y2VkMjJhNmQ0MjExMTU1ODBmMmQwNWJkZmM5NDg0YWFlNWRmY2U5N2Y3YjVkIiwiY291cnRsaXN0ZW5lci1jb20iLCJvcGluaW9ucy9zZWFyY2hfb3BpbmlvbnMiLD...",
      "provider": "courtlistener-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider-level execution results and status payloads. |
| `alexandria[].alexandriaId` | Unique request execution identifier string. |
| `alexandria[].capability` | The specific endpoint operation that was invoked (opinions/search_opinions). |
| `alexandria[].error.code` | Machine-readable error category, such as missing_option when required parameters are omitted. |
| `alexandria[].error.message` | Human-readable explanation of why the search request failed validation. |
| `alexandria[].error.status` | HTTP-style numerical status code indicating the request outcome. |
| `alexandria[].feedbackRef` | Alphanumeric reference string assigned to this response execution. |
| `alexandria[].feedbackToken` | Opaque encoded token containing request tracking and provider metadata. |
| `alexandria[].provider` | Data provider key name handling the query (courtlistener-com). |
| `creditsCost` | Numeric billing cost consumed by the request execution. |

### Notes

- At least one filter parameter—`query`, `court`, `case_name`, `judge`, `citation`, or `docket_number`—is required to execute a search.
- Court identifiers in the `court` array must match official CourtListener IDs (e.g., `scotus`, `ca9`, `nysd`); you can discover valid identifiers using [courtlistener/courts-courts](/apis/courtlistener/courts-courts).
- Keyless requests only retrieve the latest 20 results sorted by `score desc` or `dateFiled desc`; requesting subsequent pages with `cursor` or custom sorts results in an upstream blocking error.
- Dates passed to `filed_after` and `filed_before` must strictly use the `YYYY-MM-DD` format.
- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/opinions-search-opinions.json`](../../../catalog/models/courtlistener/opinions-search-opinions.json) · Store page: https://www.sandbase.ai/model/courtlistener/opinions-search-opinions
