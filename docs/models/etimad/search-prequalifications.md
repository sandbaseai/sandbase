# Etimad Tenders Search Prequalifications API: pricing, parameters and code examples

`etimad/search-prequalifications` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To list pre-qualification invitations (a separate surface from tenders and announcements).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API searches and returns public pre-qualification invitations published on the Saudi Etimad portal, which operate separately from standard tender listings. It accepts search filters including keyword queries, reference numbers, agency codes, region IDs, activity categories, and pagination parameters. Responses contain invitation metadata, contracting authority details, submission deadlines in both Gregorian and Hijri formats, and public portal URLs.

### Use cases

- Monitor upcoming pre-qualification opportunities published by specific Saudi government entities.
- Track deadlines and remaining preparation time for active public pre-qualification stages.
- Filter pre-qualification notices by industry sector activity IDs or regional locations.
- Extract public portal links to download full pre-qualification documentation and requirements.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of pre-qualification items returned in the current page. |
| `total_count` | The total number of pre-qualification records matching the search criteria across all pages. |
| `prequalifications[].reference_number` | The official 10 to 12 digit reference number assigned to the pre-qualification invitation. |
| `prequalifications[].qualification_name` | The title or subject name of the pre-qualification invitation in Arabic. |
| `prequalifications[].agency_name` | The Arabic name of the issuing government ministry, municipality, or authority. |
| `prequalifications[].last_offer_presentation_date` | The ISO 8601 Gregorian timestamp indicating the final deadline to submit pre-qualification responses. |
| `prequalifications[].last_offer_presentation_date_hijri` | The final submission deadline expressed as a Hijri date string in YYYY-MM-DD format. |
| `prequalifications[].remaining` | An object specifying the time remaining before the submission deadline in days, hours, and minutes, which can be negative if expired. |
| `prequalifications[].source_url` | The direct public visitor web URL to view full pre-qualification details on the Etimad portal. |
| `prequalifications[].tender_status_id` | The numeric identifier representing the current publication or review status of the invitation. |

### Notes

- Pagination uses 1-based indexing via `page`, and `page_size` accepts values up to a hard cap of 24 rows per page.
- Lookup identifiers such as `activity_id`, `tender_status_id`, and `tender_type_id` map to standard dictionary values available through [etimad/list-lookups](/apis/etimad/list-lookups).
- To search standard competitive bidding opportunities rather than pre-qualifications, use [etimad/search-tenders](/apis/etimad/search-tenders).
- Data comes from Etimad Tenders and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/search-prequalifications.json`](../../../catalog/models/etimad/search-prequalifications.json) · Store page: https://www.sandbase.ai/model/etimad/search-prequalifications
