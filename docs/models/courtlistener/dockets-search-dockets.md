# CourtListener Dockets Search Dockets API: pricing, parameters and code examples

`courtlistener/dockets-search-dockets` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search federal PACER dockets (RECAP archive) on CourtListener by party name, attorney, case name, docket number, judge, nature of suit, cause, court and filing dates, or look one docket up by docket_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API searches federal PACER dockets in the CourtListener RECAP archive and returns matching docket records, including case names, court names, and docket IDs. Searches can be filtered by party name, attorney, docket number, court identifiers, judge, filing date ranges, or queried directly by a specific docket ID. Responses provide up to 20 matching records per request.

### Use cases

- Look up a specific federal court docket and its metadata using a known docket ID.
- Find recent federal dockets filed against a specific party or represented by a particular attorney.
- Locate a case docket using a standard PACER docket number and court identifier.
- Monitor newly filed court actions within a specified date window and court jurisdiction.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/dockets-search-dockets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"docket_id": 10}'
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
  "count": 1,
  "count_approximate": true,
  "next_cursor": null,
  "observed_at_ms": 1797262494643,
  "previous_cursor": null,
  "results": [
    {
      "assigned_to": null,
      "assigned_to_id": null,
      "attorneys": [],
      "case_name": "Turner v. Chipotle Mexican Grill",
      "case_name_full": null,
      "cause": null,
      "chapter": null,
      "court": "Court of Appeals for the Tenth Circuit",
      "court_citation_string": null,
      "court_id": null,
      "date_argued": null,
      "date_filed": null,
      "date_terminated": null,
      "docket_id": 10,
      "docket_number": null,
      "firms": [],
      "jurisdiction_type": null,
      "jury_demand": null,
      "nature_of_suit": null,
      "pacer_case_id": null,
      "parties": [],
      "party_ids": [],
      "referred_to": null,
      "source_url": "https://www.courtlistener.com/docket/10/",
      "trustee": null
    }
  ],
  "returned": 1,
  "source_url": "https://www.courtlistener.com/feed/search/?type=r&q=docket_id%3A10"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of matching docket records found for the search query. |
| `count_approximate` | A boolean indicating whether the total count value is an estimate. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the query was executed. |
| `results[].docket_id` | The unique integer identifier for the docket in CourtListener. |
| `results[].case_name` | The title or short caption of the legal case. |
| `results[].court` | The full name of the court where the docket was filed. |
| `results[].source_url` | The direct CourtListener web URL for viewing the docket. |
| `returned` | The number of docket records returned in the current response. |
| `source_url` | The CourtListener search feed URL corresponding to the requested parameters. |

### Notes

- Court filters require valid CourtListener court identifiers (such as 'ca9' or 'nysd'); invalid IDs or state abbreviations return zero results. Use [courtlistener/courts-courts](/apis/courtlistener/courts-courts) to find valid IDs.
- Keyless access is limited to the first 20 results; pagination via cursor is unsupported and results cannot be paginated.
- Use the returned `docket_id` with [courtlistener/dockets-docket-entries](/apis/courtlistener/dockets-docket-entries) to retrieve specific entries and documents for a docket.
- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/dockets-search-dockets.json`](../../../catalog/models/courtlistener/dockets-search-dockets.json) · Store page: https://www.sandbase.ai/model/courtlistener/dockets-search-dockets
