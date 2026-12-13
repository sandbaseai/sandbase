# Etimad Tenders Search Tenders API: pricing, parameters and code examples

`etimad/search-tenders` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find tenders by keyword/filters or to resolve a 12-digit reference number to its tender_id_string before calling get_tender.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/search-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/search-tenders', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etimad/search-tenders", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etimad/search-tenders", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/etimad/search-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number.  |
| `sort` | string |  | Sort key.  |
| `query` | string |  | Free-text keyword (MultipleSearch): matched against tender name, number, agency.  |
| `area_ids` | array |  | Region ids from list_lookups kind=regions (TenderAreasIdString).  |
| `category` | number |  | TenderCategory: 0 all, 2 active/open, 3 enquiries stage, 4 offers stage, 5 opening stage, 6 awarded, 8 finished. Omitted = the site's default (all).  |
| `page_size` | number |  | Rows per page, 1-24 (the server caps every page at 24 rows).  |
| `activity_id` | number |  | Main activity id from list_lookups kind=activities.  |
| `agency_code` | string |  | 12-digit agency code from list_lookups kind=agencies. Pattern: ^[0-9]{12}$.  |
| `tender_number` | string |  | Agency tender number (TenderNumber).  |
| `sort_direction` | string |  | Sort direction.  |
| `tender_type_id` | number |  | Tender type id from list_lookups kind=tender_types (1 = منافسة عامة / public tender).  |
| `sub_activity_id` | number |  | Sub-activity id from list_lookups kind=sub_activities.  |
| `published_within` | number |  | PublishDateId: 1 any time (default here), 2 last two days, 3 last week, 4 last month, 5 last three months (the site's own UI default).  |
| `reference_number` | string |  | Exact 10-12 digit reference number. Pattern: ^[0-9]{10,12}$.  |
| `booklet_price_range` | number |  | ConditionaBookletRange band 0-6 as offered by the site's price filter.  |

## Details

Search the public (visitor) tender list of Etimad, Saudi Arabia's government procurement portal: keyword, reference number, tender number, type, activity/sub-activity, agency, regions, status category, post window, document-price band, sort and page. Returns the listing rows (ids, names, agency, type, status, fees in SAR, Gregorian and Hijri deadlines, remaining time, server clock) with the tender_id_string that get_tender needs. Data is Arabic-only as the site posts it.

### When to use

To find tenders by keyword/filters or to resolve a 12-digit reference number to its tender_id_string before calling get_tender.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/search-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_id` | number | No | Main activity id from list_lookups kind=activities. |
| `agency_code` | string | No | 12-digit agency code from list_lookups kind=agencies. Pattern: ^[0-9]{12}$. |
| `area_ids` | array<number> | No | Region ids from list_lookups kind=regions (TenderAreasIdString). |
| `booklet_price_range` | number | No | ConditionaBookletRange band 0-6 as offered by the site's price filter. |
| `category` | number | No | TenderCategory: 0 all, 2 active/open, 3 enquiries stage, 4 offers stage, 5 opening stage, 6 awarded, 8 finished. Omitted = the site's default (all). |
| `page` | number | No | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number. |
| `page_size` | number | No | Rows per page, 1-24 (the server caps every page at 24 rows). |
| `published_within` | number | No | PublishDateId: 1 any time (default here), 2 last two days, 3 last week, 4 last month, 5 last three months (the site's own UI default). |
| `query` | string | No | Free-text keyword (MultipleSearch): matched against tender name, number, agency. |
| `reference_number` | string | No | Exact 10-12 digit reference number. Pattern: ^[0-9]{10,12}$. |
| `sort` | string | No | Sort key. |
| `sort_direction` | string | No | Sort direction. |
| `sub_activity_id` | number | No | Sub-activity id from list_lookups kind=sub_activities. |
| `tender_number` | string | No | Agency tender number (TenderNumber). |
| `tender_type_id` | number | No | Tender type id from list_lookups kind=tender_types (1 = منافسة عامة / public tender). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "observed_at_ms": 1797168226514,
  "page": 1,
  "page_size": 12,
  "request_url": "https://tenders.etimad.sa/Tender/AllSupplierTendersForVisitorAsync?SortDirection=DESC&Sort=SubmitionDate&PageSize=12&IsSearch=true&PublishDateId=1&PageNumber=1",
  "source_url": "https://tenders.etimad.sa/Tender/AllTendersForVisitor",
  "tenders": [
    {
      "agency_name": "الهيئة السعودية للمياه",
      "booklet_price": 500,
      "branch_name": "ادارة الشراء - قسم مشتريات الخدمات والمشاريع",
      "buying_cost": 500,
      "currency": "SAR",
      "financial_fees": 500,
      "has_invitations": false,
      "invitation_cost": 200,
      "is_ugrp": false,
      "last_enquiries_date": "2027-01-03T16:19:04.0594726",
      "last_enquiries_date_hijri": "1448-07-25",
      "last_offer_presentation_date": "2027-01-12T09:59:00",
      "last_offer_presentation_date_hijri": "1448-08-04",
      "offers_opening_date": "2027-01-13T10:00:00",
      "offers_opening_date_hijri": "1448-08-05",
      "reference_number": "261239002046",
      "remaining": {
        "days": 29,
        "hours": 17,
        "minutes": 35
      },
      "server_time": "2026-12-13T16:23:46.2648512+03:00",
      "source_url": "https://tenders.etimad.sa/Tender/DetailsForVisitor?STenderId=%20wKnmb4H*%40%40**ukvLGdL2vWVaA%3D%3D",
      "submission_date": "2026-12-13T16:19:04.0595237",
      "tender_activity_id": 902,
      "tender_activity_name": "تقنية المعلومات",
      "tender_id": 1127461,
      "tender_id_string": " wKnmb4H*@@**ukvLGdL2vWVaA==",
      "tender_name": "إنشاء نظام لمراقبة صمود سلاسل الامداد في قطاع المياه (نشاط تقديم الخدمة)",
      "tender_number": "204834",
      "tender_status_id": 4,
      "tender_type_id": 1,
      "tender_type_name": "منافسة عامة"
    }
  ],
  "total_count": 292842
}
```

### Notes

- Data comes from Etimad Tenders through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-tenders.json`](../../../catalog/models/etimad/search-tenders.json) · Store page: https://www.sandbase.ai/model/etimad/search-tenders
