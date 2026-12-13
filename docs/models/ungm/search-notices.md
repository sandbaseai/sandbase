# UNGM Search Notices API: pricing, parameters and code examples

`ungm/search-notices` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find open UN tenders by keyword, agency (e.g.

## Pricing

- **$0.01 per call** (USD)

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

Search UN procurement notices (procurement opportunities) on UNGM, 15 per page, with the site's filters: title, description and reference text, published and deadline date ranges, publishing agencies (abbreviation or id), beneficiary countries (name or id), UNSPSC node ids and notice types; active notices only by default. Each row carries the notice id, title, agency abbreviation, notice type, reference, beneficiary country, publication date and the deadline as shown (agency local time with its GMT offset) plus a derived UTC instant.

### When to use

Start here to find open UN tenders by keyword, agency (e.g. `UNDP`), country or deadline window; pass a row's `notice_id` to get_notice for the full notice with description, contacts, links and UNSPSC codes. Use search_unspsc to find UNSPSC node ids for the `unspsc_ids` filter.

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

### Notes

- Data comes from UNGM through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/search-notices.json`](../../../catalog/models/ungm/search-notices.json) · Store page: https://www.sandbase.ai/model/ungm/search-notices
