# UNGM Search Notices API: pricing, parameters and code examples

`ungm/search-notices` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find open UN tenders by keyword, agency (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/search-notices"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ungm/search-notices', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ungm/search-notices", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ungm/search-notices", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/ungm/search-notices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 15 rows; `next_page` in the output gives the next one.  |
| `sort` | string |  | Sort order. Default: soonest deadline first, as on the site.  |
| `title` | string |  | Text the notice title must contain (the site's Title filter).  |
| `agencies` | array |  | Publishing UN organizations: an abbreviation as shown on UNGM (`UNDP`, `UNICEF`, `WFP`, case-insensitive) or a numeric UNGM agency id (`1` = UNDP). Resolved against the search page's organization list; an unknown value…  |
| `countries` | array |  | Beneficiary countries or territories: the English name as listed on UNGM (`Kenya`, `Lao People's Democratic Republic`, case-insensitive) or a numeric UNGM country id (`2403`). An unknown value is invalid_input.  |
| `reference` | string |  | Agency reference text, e.g. `UNDP-LAO-00748`.  |
| `unspsc_ids` | array |  | UNSPSC node ids (`node_id` from search_unspsc, not the 8-digit UNSPSC code).  |
| `deadline_to` | string |  | Latest deadline date, ISO `YYYY-MM-DD`. Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `description` | string |  | Text the notice description must contain.  |
| `notice_types` | array |  | Types of opportunity, the site's enum values.  |
| `published_to` | string |  | Latest publication date, ISO `YYYY-MM-DD` (inclusive). Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `deadline_from` | string |  | Earliest deadline date, ISO `YYYY-MM-DD`. The site's own default search uses today's date here; when omitted, no lower bound is sent. Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `published_from` | string |  | Earliest publication date, ISO `YYYY-MM-DD` (inclusive). Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `include_expired` | boolean |  | `true` also returns notices whose deadline has passed (the site's IsActive=false). Default: active notices only.  |

## Details

The UNGM Search Notices API retrieves active and expired United Nations procurement notices and tenders with pagination of 15 results per page. It accepts search parameters such as keywords in titles or descriptions, publishing agencies, beneficiary countries, date ranges, and UNSPSC category filters. The output provides high-level notice metadata, including identifiers, agency abbreviations, local deadline strings, and resolved UTC deadlines.

### Use cases

- Monitor new United Nations tender opportunities matching specific keywords or UNSPSC classifications.
- Track upcoming procurement deadlines for specific agencies like UNDP, FAO, or UNICEF.
- Filter procurement notices targeted at specific beneficiary countries or territories.
- Retrieve notice identifiers to look up full tender descriptions and contact information.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ungm/search-notices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agencies` | array<string> | No | Publishing UN organizations: an abbreviation as shown on UNGM (`UNDP`, `UNICEF`, `WFP`, case-insensitive) or a numeric UNGM agency id (`1` = UNDP). Resolved against the search page's organization list; an unknown value is invalid_input. |
| `countries` | array<string> | No | Beneficiary countries or territories: the English name as listed on UNGM (`Kenya`, `Lao People's Democratic Republic`, case-insensitive) or a numeric UNGM country id (`2403`). An unknown value is invalid_input. |
| `deadline_from` | string | No | Earliest deadline date, ISO `YYYY-MM-DD`. The site's own default search uses today's date here; when omitted, no lower bound is sent. Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `deadline_to` | string | No | Latest deadline date, ISO `YYYY-MM-DD`. Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `description` | string | No | Text the notice description must contain. |
| `include_expired` | boolean | No | `true` also returns notices whose deadline has passed (the site's IsActive=false). Default: active notices only. |
| `notice_types` | array<string> | No | Types of opportunity, the site's enum values. |
| `page` | number | No | 1-based page of 15 rows; `next_page` in the output gives the next one. |
| `published_from` | string | No | Earliest publication date, ISO `YYYY-MM-DD` (inclusive). Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `published_to` | string | No | Latest publication date, ISO `YYYY-MM-DD` (inclusive). Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `reference` | string | No | Agency reference text, e.g. `UNDP-LAO-00748`. |
| `sort` | string | No | Sort order. Default: soonest deadline first, as on the site. |
| `title` | string | No | Text the notice title must contain (the site's Title filter). |
| `unspsc_ids` | array<number> | No | UNSPSC node ids (`node_id` from search_unspsc, not the 8-digit UNSPSC code). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 15,
  "has_next": false,
  "next_page": null,
  "observed_at_ms": 1797168228670,
  "page": 1,
  "page_size": 15,
  "query": {
    "agency_ids": [],
    "country_ids": [],
    "deadline_from": null,
    "deadline_to": null,
    "description": null,
    "include_expired": false,
    "notice_types": [],
    "page": 1,
    "published_from": null,
    "published_to": null,
    "reference": null,
    "sort": "deadline_asc",
    "title": null,
    "unspsc_ids": []
  },
  "records": [
    {
      "agency": "UNDP",
      "beneficiary_country": "Sudan",
      "deadline_local": "2026-12-13T11:00:00",
      "deadline_text": "13-Dec-2026 11:00 (GMT -4.00)",
      "deadline_utc": "2026-12-13T15:00:00Z",
      "deadline_utc_offset": "-04:00",
      "notice_id": 324880,
      "notice_type": "Request for quotation",
      "published_on": "2026-12-06",
      "reference": "UNDP-SDN-00552,1",
      "remaining_days": 0.0667986589803241,
      "source_url": "https://www.ungm.org/Public/Notice/324880",
      "title": "Re-advertisement - Construction of two new Water Yards in - White Nile State"
    }
  ],
  "source_url": "https://www.ungm.org/Public/Notice",
  "total_count": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of procurement notice records returned in the current response page. |
| `has_next` | Boolean indicator showing whether another page of search results is available. |
| `records[].notice_id` | Unique integer identifier for the notice on the United Nations Global Marketplace. |
| `records[].agency` | Short code or abbreviation for the publishing United Nations organization, such as UNDP or FAO. |
| `records[].beneficiary_country` | Name of the country or territory where the procurement takes place or delivers aid. |
| `records[].deadline_utc` | Submission deadline expressed as an ISO 8601 UTC timestamp. |
| `records[].deadline_text` | Original deadline string as displayed on UNGM, specifying local time and GMT offset. |
| `records[].remaining_days` | Decimal number of days left before the notice reaches its submission deadline. |
| `records[].published_on` | Date the notice was published, formatted as an ISO YYYY-MM-DD string. |
| `records[].source_url` | Direct URL to view the public procurement notice on the UNGM website. |

### Notes

- Dates for `deadline_from`, `deadline_to`, `published_from`, and `published_to` must use the ISO `YYYY-MM-DD` format.
- Results are paginated at 15 items per page; pass the incremented `page` number or check `has_next` and `next_page` to navigate.
- To retrieve UNSPSC identifiers for the `unspsc_ids` array, use [ungm/search-unspsc](/apis/ungm/search-unspsc).
- Pass a record's `notice_id` to [ungm/get-notice](/apis/ungm/get-notice) to fetch the full tender details, contact points, and documentation.
- Data comes from UNGM and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/search-notices.json`](../../../catalog/models/ungm/search-notices.json) · Store page: https://www.sandbase.ai/model/ungm/search-notices
