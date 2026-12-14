# Etimad Tenders Search Announcements API: pricing, parameters and code examples

`etimad/search-announcements` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To list direct-buy / limited-tender notices, which are not in search_tenders.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/search-announcements"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/search-announcements', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etimad/search-announcements", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etimad/search-announcements", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/etimad/search-announcements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number.  |
| `query` | string |  | AnnouncementName keyword.  |
| `area_id` | number |  | Region id (list_lookups kind=regions).  |
| `page_size` | number |  | Rows per page, 1-24 (the server caps every page at 24 rows).  |
| `activity_id` | number |  | Activity id.  |
| `agency_code` | string |  | Pattern: ^[0-9]{12}$.  |
| `active_status` | number |  | AnnouncementActiveStatusId: 1 active, 2 finished (as offered by the site's status filter).  |
| `sort_direction` | string |  | Sort direction.  |
| `tender_type_id` | number |  | 2 direct buy, 4 limited tender (list_lookups kind=announcement_types).  |
| `sub_activity_id` | number |  | Sub activity id.  |
| `published_within` | number |  | AnnouncementPublishDateCriteriaId 1-4 as offered by the site's post-date filter.  |
| `reference_number` | string |  | Pattern: ^[0-9]{10,12}$.  |

## Details

This API retrieves public announcements for direct-purchase and limited-tender opportunities from the Etimad portal that are not included in general tender listings. It accepts search parameters such as keywords, reference numbers, agency codes, regions, activities, and publication date filters. All queries are paginated and return announcement metadata including dates, durations, and issuing authorities.

### Use cases

- Monitor newly published direct-buy notices issued by government agencies.
- Track limited-tender opportunities matching specific regional IDs or business activities.
- Filter and audit concluded or active procurement announcements by reference number.
- Synchronize application deadlines and publication dates into procurement management workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/search-announcements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `active_status` | number | No | AnnouncementActiveStatusId: 1 active, 2 finished (as offered by the site's status filter). |
| `activity_id` | number | No | Activity id. |
| `agency_code` | string | No | Pattern: ^[0-9]{12}$. |
| `area_id` | number | No | Region id (list_lookups kind=regions). |
| `page` | number | No | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number. |
| `page_size` | number | No | Rows per page, 1-24 (the server caps every page at 24 rows). |
| `published_within` | number | No | AnnouncementPublishDateCriteriaId 1-4 as offered by the site's post-date filter. |
| `query` | string | No | AnnouncementName keyword. |
| `reference_number` | string | No | Pattern: ^[0-9]{10,12}$. |
| `sort_direction` | string | No | Sort direction. |
| `sub_activity_id` | number | No | Sub activity id. |
| `tender_type_id` | number | No | 2 direct buy, 4 limited tender (list_lookups kind=announcement_types). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "announcements": [
    {
      "agency_code": "022001000392",
      "agency_name": "تجمع جازان الصحي",
      "announcement_details": "إصدار تراخيص الترميز الطبي للمراكز الصحية ومركز الأسنان التخصصي بتجمع جازان الصحي (المرحلة الثالثة) - 261241003346",
      "announcement_id_string": "O1p wYernRmAxEu5xPLWuw==",
      "announcement_name": "إصدار تراخيص الترميز الطبي للمراكز الصحية ومركز الأسنان التخصصي بتجمع جازان الصحي (المرحلة الثالثة)",
      "announcement_period_days": 10,
      "announcement_period_working_days": 10,
      "last_applying_date_hijri": "14‏/07‏/1448",
      "last_applying_date_text": "23/12/2026",
      "published_date": "2026-12-13T10:40:56.6565363",
      "published_date_hijri": "04‏/07‏/1448",
      "published_date_text": "13/12/2026",
      "reference_number": "261241003346",
      "status": "معتمد",
      "status_id": 3,
      "tender_type": "شراء مباشر"
    }
  ],
  "count": 12,
  "observed_at_ms": 1797168222465,
  "page": 1,
  "page_size": 12,
  "request_url": "https://tenders.etimad.sa/Announcement/AllVisitorAnnouncementsPaging?SortDirection=DESC&Sort=SubmitionDate&PageSize=12&PageNumber=1",
  "source_url": "https://tenders.etimad.sa/Announcement/AllVisitorAnnouncements",
  "total_count": 1951
}
```

### Response fields

| Field | Meaning |
|---|---|
| `announcements[].agency_code` | The 12-digit numeric identifier for the issuing government agency. |
| `announcements[].agency_name` | The Arabic name of the government entity publishing the notice. |
| `announcements[].announcement_name` | The title or brief description of the direct-buy or limited-tender procurement. |
| `announcements[].reference_number` | The unique procurement announcement reference number, typically 10 to 12 digits. |
| `announcements[].published_date` | The Gregorian publication timestamp formatted in ISO 8601. |
| `announcements[].last_applying_date_hijri` | The deadline date for supplier applications expressed in the Hijri calendar (DD/MM/YYYY). |
| `announcements[].announcement_period_days` | The total duration in calendar days allocated for the announcement window. |
| `announcements[].tender_type` | The classification of the notice in Arabic, such as direct buy or limited tender. |
| `total_count` | The total number of announcements matching the request criteria across all pages. |

### Notes

- Pagination is 1-based, and the server limits results to a maximum of 24 records per page via `page_size`.
- Lookup values for filters such as `area_id` and `tender_type_id` can be retrieved using [etimad/list-lookups](/apis/etimad/list-lookups).
- This endpoint covers direct-buy and limited-tender listings; standard competitive bids must be queried using [etimad/search-tenders](/apis/etimad/search-tenders).
- Detailed announcement pages require supplier portal authentication and are not accessible via this listing endpoint.
- Data comes from Etimad Tenders and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-announcements.json`](../../../catalog/models/etimad/search-announcements.json) · Store page: https://www.sandbase.ai/model/etimad/search-announcements
