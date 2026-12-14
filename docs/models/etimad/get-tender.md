# Etimad Tenders Get Tender API: pricing, parameters and code examples

`etimad/get-tender` · data API · Etimad · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_tenders, to read one tender's full public notice.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Etimad Tenders Get Tender API retrieves full public tender details, including general metadata, key milestone dates, and classification information. It accepts a unique tender ID string or a full public details URL, with an optional parameter to select specific sub-sections to fetch. All original text fields, labels, and status descriptions are returned in Arabic as published.

### Use cases

- Extracting submission deadlines and opening dates after identifying tenders using etimad/search-tenders.
- Analyzing contractor classification fields and required execution regions for eligibility checks.
- Retrieving the detailed scope of work and issuing agency metadata for public procurement reporting.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
        "hijri": null,
        "label": "آخر موعد لإستلام الإستفسارات",
        "text": "03/11/2026 23‏/05‏/1448",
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
  "observed_at_ms": 1797168224370,
  "purpose": "تشغيل وصيانة محطة معالجة مياه الصرف الصحي لمدة 5 سنوات لجامعة الملك سعود بن عبدالعزيز للعلوم الصحية التابعة لوزراة الحرس الوطني بالمنطقة الوسطى والغربية",
  "reference_number": "260639010130",
  "source_url": "https://tenders.etimad.sa/Tender/DetailsForVisitor?STenderId=yCXTwlfa9SRZE2o67WnycQ%3D%3D",
  "status": "تم فتح العروض الفنية",
  "submission_method": "ملفين منفصلين ( فني ومالي)",
  "tender_id_string": "yCXTwlfa9SRZE2o67WnycQ==",
  "tender_name": "عقد تشغيل وصيانة محطة معالجة مياه الصرف الصحي لمدة 5 سنوات لجامعة الملك سعود بن عبدالعزيز للعلوم الصحية التابعة لوزراة الحرس الوطني بالمنطقة الوسطى والغربية ...",
  "tender_number": "كاساو/2026/009",
  "tender_type": "منافسة عامة"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `tender_id_string` | The unique identifier string representing the tender on the portal. |
| `tender_name` | The official Arabic title and summary description of the tender. |
| `agency_name` | The name of the government or public entity issuing the tender. |
| `documents_price` | The cost to purchase the tender documents, denominated in the local currency (SAR). |
| `status` | The current operational status of the procurement process in Arabic. |
| `dates.last_offer_presentation_date` | The final submission deadline date for vendor offers in DD/MM/YYYY format. |
| `dates.offers_opening_time` | The scheduled time when submitted bids are officially opened. |
| `classification.classification_field` | The required vendor contractor classification domain in Arabic. |
| `classification.regions[].region` | The administrative region within Saudi Arabia where the contract will be executed. |
| `basic_fields[].label` | The Arabic display label for key procurement metadata fields. |

### Notes

- Tender identifiers can be supplied either as the raw `tender_id_string` from [etimad/search-tenders](/apis/etimad/search-tenders) or as a full URL containing the `STenderId` query parameter.
- Supplying an unknown ID or an outdated system identifier results in a `not_found` response due to portal redirect behavior.
- The `sections` parameter can be used to limit responses to specific lazy-loaded tabs like `dates` or relations.
- Data comes from Etimad Tenders and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etimad/get-tender.json`](../../../catalog/models/etimad/get-tender.json) · Store page: https://www.sandbase.ai/model/etimad/get-tender
