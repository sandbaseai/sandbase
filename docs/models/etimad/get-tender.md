# Etimad Tenders Get Tender API: pricing, parameters and code examples

`etimad/get-tender` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_tenders, to read one tender's full public notice.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etimad/get-tender", "tender_id_string": "yCXTwlfa9SRZE2o67WnycQ=="}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etimad/get-tender', {'tender_id_string': 'yCXTwlfa9SRZE2o67WnycQ=='})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etimad/get-tender", {
  "tender_id_string": "yCXTwlfa9SRZE2o67WnycQ=="
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etimad/get-tender", sandbase.Params{
	"tender_id_string": "yCXTwlfa9SRZE2o67WnycQ==",
})
```

Same call via the path form: `POST /v1/api/etimad/get-tender` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sections` | array |  | Lazy tabs to fetch in addition to the basic information; default both.  |
| `tender_id_string` | string | yes | The tender_id_string exactly as returned by search_tenders (e.g. 'yCXTwlfa9SRZE2o67WnycQ=='), or a full DetailsForVisitor URL containing STenderId=.  |

## Details

Public detail of one tender by its tender_id_string (from search_tenders rows or a pasted /Tender/DetailsForVisitor?STenderId= URL): basic information (name, number, reference, purpose, document price, status, contract duration, insurance, type, agency, submission method, guarantees), the dates tab (enquiry deadline, offer deadline with time, opening date, expected award, work start; Gregorian and Hijri) and the classification tab (contractor classification field, execution place with regions and cities, activities, construction and maintenance works). Three GETs: DetailsForVisitor, GetTenderDatesViewComponenet, GetRelationsDetailsViewComponenet. All labels and values are Arabic as printed. An unknown or old-system id is not_found (the site redirects it to its login page).

### When to use

After search_tenders, to read one tender's full public notice.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etimad/get-tender" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tender_id_string": "yCXTwlfa9SRZE2o67WnycQ=="}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sections` | array<string> | No | Lazy tabs to fetch in addition to the basic information; default both. |
| `tender_id_string` | string | Yes | The tender_id_string exactly as returned by search_tenders (e.g. 'yCXTwlfa9SRZE2o67WnycQ=='), or a full DetailsForVisitor URL containing STenderId=. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "agency_name": "جامعة الملك سعود بن عبد العزیز للعلوم الصحیة",
  "basic_fields": [
    {
      "label": "اسم المنافسة",
      "value": "عقد تشغيل وصيانة محطة معالجة مياه الصرف الصحي لمدة 5 سنوات لجامعة الملك سعود بن عبدالعزيز للعلوم الصحية التابعة لوزراة الحرس الوطني بالمنطقة الوسطى والغربية ..."
    }
  ],
  "classification": {
    "activities": [
      "التشغيل والصيانة والنظافة للمنشآت - التشغيل والصيانة"
    ],
    "classification_field": "قطاع التشغيل والصيانة والخدمات",
    "construction_works": [],
    "details": "عقد تشغيل وصيانة محطة معالجة مياه الصرف الصحي لمدة 5 سنوات لجامعة الملك سعود بن عبدالعزيز للعلوم الصحية التابعة لوزراة الحرس الوطني بالمنطقة الوسطى والغربية ...",
    "execution_place": "داخل المملكة",
    "fields": [
      {
        "label": "مجال التصنيف",
        "value": "قطاع التشغيل والصيانة والخدمات"
      }
    ],
    "maintenance_works": [
      "صيانة وتشغيل أعمال المياه والصرف الصحي"
    ],
    "regions": [
      {
        "cities": [
          "الرياض"
        ],
        "region": "منطقة الرياض"
      }
    ]
  },
  "contract_duration": "5 سنة",
  "currency": "SAR",
  "dates": {
    "entries": [
      {
        "gregorian": "03/11/2026",
        "hijri": "23/05/1448",
        "label": "آخر موعد لإستلام الإستفسارات",
        "text": "03/11/2026 23/05/1448",
        "time": null
      }
    ],
    "expected_award_date": "03/01/2027",
    "last_enquiries_date": "03/11/2026",
    "last_offer_presentation_date": "08/11/2026",
    "last_offer_presentation_time": "09:59 AM",
    "offer_opening_place": "ادارة العقود والتموين بجامعه الملك سعود بن عبدالعزيز للعلوم الصحية في الرياض",
    "offers_opening_date": "09/11/2026",
    "offers_opening_time": "10:00 AM",
    "work_start_date": "01/02/2027"
  },
  "documents_price": 1500,
  "final_guarantee": "5.00",
  "initial_guarantee": "ضمان إبتدائى",
  "insurance_required": "نعم",
  "last_offer_presentation_date": "2026-11-08",
  "observed_at_ms": 1791131846590,
  "purpose": "تشغيل وصيانة محطة معالجة مياه الصرف الصحي لمدة 5 سنوات لجامعة الملك سعود بن عبدالعزيز للعلوم الصحية التابعة لوزراة الحرس الوطني بالمنطقة الوسطى والغربية",
  "reference_number": "260639010130",
  "source_url": "https://tenders.etimad.sa/Tender/DetailsForVisitor?STenderId=yCXTwlfa9SRZE2o67WnycQ%3D%3D",
  "status": "معتمدة",
  "submission_method": "ملفين منفصلين ( فني ومالي)",
  "tender_id_string": "yCXTwlfa9SRZE2o67WnycQ==",
  "tender_name": "عقد تشغيل وصيانة محطة معالجة مياه الصرف الصحي لمدة 5 سنوات لجامعة الملك سعود بن عبدالعزيز للعلوم الصحية التابعة لوزراة الحرس الوطني بالمنطقة الوسطى والغربية ...",
  "tender_number": "كاساو/2026/009",
  "tender_type": "منافسة عامة"
}
```

### Notes

- Data comes from Etimad Tenders through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/get-tender.json`](../../../catalog/models/etimad/get-tender.json) · Store page: https://www.sandbase.ai/model/etimad/get-tender
