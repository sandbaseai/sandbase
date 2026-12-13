# Etimad Tenders Search Prequalifications API: pricing, parameters and code examples

`etimad/search-prequalifications` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To list pre-qualification invitations (a separate surface from tenders and announcements).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/search-prequalifications"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/search-prequalifications', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etimad/search-prequalifications", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etimad/search-prequalifications", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/etimad/search-prequalifications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number.  |
| `query` | string |  | TenderName keyword.  |
| `area_ids` | array |  | Area ids.  |
| `page_size` | number |  | Rows per page, 1-24 (the server caps every page at 24 rows).  |
| `activity_id` | number |  | Activity id.  |
| `agency_code` | string |  | Pattern: ^[0-9]{12}$.  |
| `tender_type_id` | number |  | Tender type id.  |
| `sub_activity_id` | number |  | Sub activity id.  |
| `reference_number` | string |  | Pattern: ^[0-9]{10,12}$.  |
| `tender_status_id` | number |  | Tender status id.  |

## Details

Pre-qualification invitations open to visitors (AllPreQualificationsAsync): keyword, reference number, agency, type, status, activity and region filters with paging. Rows carry the invitation name, agency, type, Gregorian and Hijri deadlines, remaining time and the public detail URL.

### When to use

To list pre-qualification invitations (a separate surface from tenders and announcements).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/search-prequalifications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `activity_id` | number | No | Activity id. |
| `agency_code` | string | No | Pattern: ^[0-9]{12}$. |
| `area_ids` | array<number> | No | Area ids. |
| `page` | number | No | 1-based page number. The response reports the total and the runner's `next_cursor` carries the next page number. |
| `page_size` | number | No | Rows per page, 1-24 (the server caps every page at 24 rows). |
| `query` | string | No | TenderName keyword. |
| `reference_number` | string | No | Pattern: ^[0-9]{10,12}$. |
| `sub_activity_id` | number | No | Sub activity id. |
| `tender_status_id` | number | No | Tender status id. |
| `tender_type_id` | number | No | Tender type id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 12,
  "observed_at_ms": 1797168225205,
  "page": 1,
  "page_size": 12,
  "prequalifications": [
    {
      "activity_description": "أنشطة مجال المساحة والمعلومات الجيومكانية",
      "agency_code": "019005001000",
      "agency_name": "أمانة محافظة جدة",
      "created_date": "2026-12-08T09:29:36.5936643",
      "inside_ksa": true,
      "last_enquiries_date": "2026-12-15T00:00:00",
      "last_enquiries_date_hijri": "1448-07-06",
      "last_offer_presentation_date": "2026-12-22T20:00:00",
      "last_offer_presentation_date_hijri": "1448-07-13",
      "offers_checking_date": "2026-12-23T09:20:00",
      "offers_checking_date_hijri": "1448-07-14",
      "qualification_name": "مقدمي خدمات الأعمال الجيومكانية",
      "qualification_type": "تأهيل مسبق",
      "reference_number": "261240002019",
      "remaining": {
        "days": 9,
        "hours": 3,
        "minutes": 36
      },
      "source_url": "https://tenders.etimad.sa/Qualification/PrequalificationVisitorDetails/8KFzI%2Bl%2BsgfIrFHO*%40%40**HctbQ%3D%3D",
      "submission_date": "2026-12-13T13:40:13.4779288",
      "submission_date_hijri": "1448-07-04",
      "tender_id": 1127441,
      "tender_id_string": "8KFzI l sgfIrFHO*@@**HctbQ==",
      "tender_status_id": 4,
      "tender_type_id": 3
    }
  ],
  "request_url": "https://tenders.etimad.sa/Qualification/AllPreQualificationsAsync?PageSize=12&pageNumber=1",
  "source_url": "https://tenders.etimad.sa/Qualification/QualificationsForVisitor",
  "total_count": 7867
}
```

### Notes

- Data comes from Etimad Tenders through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-prequalifications.json`](../../../catalog/models/etimad/search-prequalifications.json) · Store page: https://www.sandbase.ai/model/etimad/search-prequalifications
