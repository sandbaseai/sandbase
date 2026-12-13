# CourtListener Dockets Search Dockets API: pricing, parameters and code examples

`courtlistener/dockets-search-dockets` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search federal PACER dockets (RECAP archive) on CourtListener by party name, attorney, case name, docket number, judge, nature of suit, cause, court and filing dates, or look one docket up by docket_id.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/dockets-search-dockets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('courtlistener/dockets-search-dockets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("courtlistener/dockets-search-dockets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "courtlistener/dockets-search-dockets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/courtlistener/dockets-search-dockets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cause` | string |  | Cause.  |
| `court` | array |  | CourtListener court ids (not jurisdiction or state names) to restrict the search to, e.g. scotus, ca9, nysd, cal, calctapp, ny, nyappdiv, tex, texapp, fla. An unknown id such as texas, tx or ca matches nothing and…  |
| `judge` | string |  | Assigned judge name.  |
| `query` | string |  | Full-text query over docket metadata; supports fielded clauses such as party:(Google) or docketNumber:"1:20-cv-03010".  |
| `cursor` | string |  | Not served keyless: the feeds have no further pages, so any cursor fails with a non-retryable upstream_blocked error.  |
| `order_by` | string |  | Keyless feeds always return the newest matches first. score desc (default) and dateFiled desc are accepted; other orders need a CourtListener API token and fail with a non-retryable upstream_blocked error.  |
| `case_name` | string |  | Case name.  |
| `docket_id` | number |  | CourtListener docket id for a single-docket lookup.  |
| `party_name` | string |  | Party name. CourtListener stems and tokenizes it, so Bakers also matches Baker; set party_name_exact for an exact phrase.  |
| `filed_after` | string |  | Earliest filing date, inclusive (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `filed_before` | string |  | Latest filing date, inclusive (YYYY-MM-DD). Use the same date as filed_after for a single day. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `attorney_name` | string |  | Attorney name.  |
| `docket_number` | string |  | PACER docket number, e.g. 1:20-cv-03010. Combine with court for an exact match.  |
| `nature_of_suit` | string |  | Nature of suit.  |
| `party_name_exact` | boolean |  | Match party_name as an exact quoted phrase without stemming, so Bakers no longer matches Baker or Bake. Requires party_name.  |

## Details

This API searches federal PACER court dockets from the CourtListener RECAP archive and returns matching docket records, including docket IDs, case names, and courts. Requests require at least one search filter such as a docket number, case name, party name, or attorney name, or a direct lookup via docket ID. Unauthenticated queries return the 20 newest matching records.

### Use cases

- Look up a specific court case by its PACER docket number and court identifier.
- Retrieve recent federal docket filings involving a specific company or individual party name.
- Track ongoing litigation assigned to a particular federal judge.
- Find a case's unique docket ID to retrieve its full history using the docket entries endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/dockets-search-dockets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `attorney_name` | string | No | Attorney name. |
| `case_name` | string | No | Case name. |
| `cause` | string | No | Cause. |
| `court` | array<string> | No | CourtListener court ids (not jurisdiction or state names) to restrict the search to, e.g. scotus, ca9, nysd, cal, calctapp, ny, nyappdiv, tex, texapp, fla. An unknown id such as texas, tx or ca matches nothing and returns zero results. List every court you need: ny does not include nyappdiv. Use the courts function to find ids (jurisdiction S / SA are state supreme and appellate courts). |
| `cursor` | string | No | Not served keyless: the feeds have no further pages, so any cursor fails with a non-retryable upstream_blocked error. |
| `docket_id` | number | No | CourtListener docket id for a single-docket lookup. |
| `docket_number` | string | No | PACER docket number, e.g. 1:20-cv-03010. Combine with court for an exact match. |
| `filed_after` | string | No | Earliest filing date, inclusive (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `filed_before` | string | No | Latest filing date, inclusive (YYYY-MM-DD). Use the same date as filed_after for a single day. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `judge` | string | No | Assigned judge name. |
| `nature_of_suit` | string | No | Nature of suit. |
| `order_by` | string | No | Keyless feeds always return the newest matches first. score desc (default) and dateFiled desc are accepted; other orders need a CourtListener API token and fail with a non-retryable upstream_blocked error. |
| `party_name` | string | No | Party name. CourtListener stems and tokenizes it, so Bakers also matches Baker; set party_name_exact for an exact phrase. |
| `party_name_exact` | boolean | No | Match party_name as an exact quoted phrase without stemming, so Bakers no longer matches Baker or Bake. Requires party_name. |
| `query` | string | No | Full-text query over docket metadata; supports fielded clauses such as party:(Google) or docketNumber:"1:20-cv-03010". |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2489c354fe2181ff9a7bdbc4a837dadb73296472856edad18de7c029a2173300",
      "capability": "dockets/search_dockets",
      "error": {
        "code": "missing_option",
        "message": "dockets/search_dockets requires one of query or docket_id or docket_number or case_name or party_name or attorney_name or judge or nature_of_suit or cause or...",
        "status": 400
      },
      "feedbackRef": "aC1s_hXGSAz",
      "feedbackToken": "v1.WyIyNDg5YzM1NGZlMjE4MWZmOWE3YmRiYzRhODM3ZGFkYjczMjk2NDcyODU2ZWRhZDE4ZGU3YzAyOWEyMTczMzAwIiwiY291cnRsaXN0ZW5lci1jb20iLCJkb2NrZXRzL3NlYXJjaF9kb2NrZXRzIiwxNz...",
      "provider": "courtlistener-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response objects returned by the service provider for the requested operation. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to the specific query execution. |
| `alexandria[].capability` | The specific API capability or endpoint that executed the request. |
| `alexandria[].provider` | The underlying data provider serving the court record information. |
| `alexandria[].feedbackRef` | Short reference code used to track request diagnostics and feedback. |
| `alexandria[].feedbackToken` | Signed token string allowing reporting or follow-up on this specific query result. |
| `alexandria[].error.code` | Machine-readable error classification code when a query is invalid. |
| `alexandria[].error.message` | Human-readable explanation describing why the request failed to execute. |
| `alexandria[].error.status` | Standard HTTP status code associated with the error condition. |

### Notes

- Requests require at least one qualifying search parameter, such as `query`, `docket_id`, `docket_number`, `case_name`, or `party_name`; empty requests return a 400 error.
- The `court` parameter requires valid CourtListener court identifier strings, which can be identified using [courtlistener/courts-courts](/apis/courtlistener/courts-courts).
- Pagination via `cursor` is unavailable for unauthenticated requests, and sort order is limited to `score desc` and `dateFiled desc`.
- Once a `docket_id` is obtained from search results, use [courtlistener/dockets-docket-entries](/apis/courtlistener/dockets-docket-entries) to inspect individual document filings.
- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/dockets-search-dockets.json`](../../../catalog/models/courtlistener/dockets-search-dockets.json) · Store page: https://www.sandbase.ai/model/courtlistener/dockets-search-dockets
