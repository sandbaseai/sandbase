# Etimad Tenders Search Announcements API: pricing, parameters and code examples

`etimad/search-announcements` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To list direct-buy / limited-tender notices, which are not in search_tenders.

## Pricing

- **$0.01 per call** (USD)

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

Public announcements of direct-buy and limited-tender opportunities (AllVisitorAnnouncementsPaging): keyword, reference number, region, activity, agency, post window, active status and type filters with paging. Rows carry the name, details text, agency, status, period and publication/last-apply dates (Gregorian and Hijri). The announcement detail page itself requires a supplier login and is not covered.

### When to use

To list direct-buy / limited-tender notices, which are not in search_tenders.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "announcements": [
    {
      "agency_code": "081000000000",
      "agency_name": "الهيئة العامة للترفيه",
      "announcement_details": "توفير رخصة التطبيق الموحد للتراسل الفوري - 261041000932",
      "announcement_id_string": "dqv Tauz2XGNaaaWg9Fp4g==",
      "announcement_name": "توفير رخصة التطبيق الموحد للتراسل الفوري",
      "announcement_period_days": 10,
      "announcement_period_working_days": 10,
      "last_applying_date_hijri": "03/05/1448",
      "last_applying_date_text": "14/10/2026",
      "published_date": "2026-10-04T13:34:51.4285144",
      "published_date_hijri": "23/04/1448",
      "published_date_text": "04/10/2026",
      "reference_number": "261041000932",
      "status": "معتمد",
      "status_id": 3,
      "tender_type": "شراء مباشر"
    }
  ],
  "count": 6,
  "observed_at_ms": 1791131873750,
  "page": 1,
  "page_size": 6,
  "request_url": "https://tenders.etimad.sa/Announcement/AllVisitorAnnouncementsPaging?AreasId=1&AnnouncementActiveStatusId=1&TenderTypeId=2&SortDirection=DESC&Sort=SubmitionD...",
  "source_url": "https://tenders.etimad.sa/Announcement/AllVisitorAnnouncements",
  "total_count": 1617
}
```

### Notes

- Data comes from Etimad Tenders through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-announcements.json`](../../../catalog/models/etimad/search-announcements.json) · Store page: https://www.sandbase.ai/model/etimad/search-announcements
