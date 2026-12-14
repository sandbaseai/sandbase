# BidNet Search Solicitations API: pricing, parameters and code examples

`bidnet/search-solicitations` · data API · BidNet Direct · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find solicitations by keyword, state or category; pass a row's `id` and `kind` (or `detail_url`) to `get_solicitation`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bidnet/search-solicitations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bidnet/search-solicitations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bidnet/search-solicitations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bidnet/search-solicitations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bidnet/search-solicitations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 25 rows.  |
| `status` | string |  | `open` (default) searches current bids; `closed` searches the historical archive.  |
| `sort_by` | string |  | Sort by.  |
| `keywords` | string |  | Free-text keywords matched against the notice title and description.  |
| `category_id` | number |  | NAICS-sector category id from `list_categories` (Construction 320204, Utilities 320179).  |
| `location_id` | number |  | State / territory id from `list_locations` (Colorado 49, California 43, Alabama 19).  |
| `content_group` | string |  | Restrict to bids published by BidNet member agencies, aggregated state & local notices, or federal notices.  |
| `sort_direction` | string |  | Uppercase only; the site answers HTTP 400 to lowercase values.  |

## Details

This API searches BidNet Direct for open or closed public sector solicitations based on user-supplied criteria. It accepts filters such as keywords, location IDs, category IDs, content groups, and publication dates, returning pages of 25 bid summaries. Each result provides core bid metadata, status details, and references for fetching full solicitation documents.

### Use cases

- Monitoring newly published government contract solicitations within a specific state or territory.
- Searching for active construction or utility RFPs using standardized NAICS category IDs.
- Retrieving closed solicitation records to analyze historical procurement and bidding patterns.
- Gathering solicitation IDs and detail URLs to fetch complete bid specifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bidnet/search-solicitations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | number | No | NAICS-sector category id from `list_categories` (Construction 320204, Utilities 320179). |
| `content_group` | string | No | Restrict to bids published by BidNet member agencies, aggregated state & local notices, or federal notices. |
| `keywords` | string | No | Free-text keywords matched against the notice title and description. |
| `location_id` | number | No | State / territory id from `list_locations` (Colorado 49, California 43, Alabama 19). |
| `page` | number | No | 1-based page of 25 rows. |
| `sort_by` | string | No | Sort by. |
| `sort_direction` | string | No | Uppercase only; the site answers HTTP 400 to lowercase values. |
| `status` | string | No | `open` (default) searches current bids; `closed` searches the historical archive. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 25,
  "keywords": null,
  "next_page": 2,
  "observed_at_ms": 1797168774554,
  "page": 1,
  "page_count": 400,
  "results": [
    {
      "closing_date": "2026-12-30",
      "detail_url": "https://www.bidnetdirect.com/new-york/solicitations/open-bids/Real-Estate-Agent/0000446401?origin=0",
      "group": "Member Agency Bids",
      "id": "0000446401",
      "internal_id": "10399800251",
      "kind": "solicitation",
      "location": "New York",
      "publication_date": "2026-12-12",
      "state_slug": "new-york",
      "time_remaining": "17 day(s) left",
      "title": "Real Estate Agent"
    }
  ],
  "source_url": "https://www.bidnetdirect.com/public/solicitations/open?pageNumber=1",
  "status": "open",
  "total_results": 27911
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of solicitation items returned in the current response page. |
| `next_page` | The page number for the next set of results, or null if on the last page. |
| `total_results` | The total count of solicitations matching the search filters across all pages. |
| `results[].id` | The unique reference identifier for the solicitation or notice. |
| `results[].kind` | The bid record type, either 'solicitation' for BidNet-hosted postings or 'notice' for aggregated statewide and federal notices. |
| `results[].title` | The title or subject line describing the procurement opportunity. |
| `results[].closing_date` | The bid submission deadline in YYYY-MM-DD format. |
| `results[].publication_date` | The date the solicitation was published in YYYY-MM-DD format. |
| `results[].detail_url` | The full BidNet Direct web address for viewing the solicitation details. |

### Notes

- Results are fixed at 25 items per page; custom page sizes are ignored.
- The sort_direction parameter must be uppercase ('ASC' or 'DESC'); sending lowercase values returns an HTTP 400 error.
- Retrieve valid input values for location_id and category_id using [bidnet/list-locations](/apis/bidnet/list-locations) and [bidnet/list-categories](/apis/bidnet/list-categories).
- Pass a result's id and kind (or detail_url) to [bidnet/get-solicitation](/apis/bidnet/get-solicitation) to retrieve complete solicitation details.
- Data comes from BidNet and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bidnet/search-solicitations.json`](../../../catalog/models/bidnet/search-solicitations.json) · Store page: https://www.sandbase.ai/model/bidnet/search-solicitations
