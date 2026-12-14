# WIPO Brand Database Get Trademark API: pricing, parameters and code examples

`wipo/get-trademark` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_trademarks, with a result's st13.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wipo/get-trademark", "st13": "QA502023000167210"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wipo/get-trademark', {'st13': 'QA502023000167210'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wipo/get-trademark", {
  "st13": "QA502023000167210"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wipo/get-trademark", sandbase.Params{
	"st13": "QA502023000167210",
})
```

Same call via the path form: `POST /v1/api/wipo/get-trademark` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lang` | string |  | Label language passed to the API (the site offers en, fr, es, ...). Record text stays in its source languages. Pattern: ^[a-z]{2}$.  |
| `st13` | string | yes | ST.13 record identifier, e.g. QA502023000167210. Pattern: ^[A-Z]{2}[0-9A-Z]{8,30}$.  |

## Details

Returns a complete trademark record retrieved by its ST.13 record identifier. It provides mark details, filing and registration dates, Nice classification terms, applicant and representative details, and prosecution history. Pass an ST.13 identifier and an optional two-letter language code to specify label localization.

### Use cases

- Fetch detailed trademark information after identifying candidate records using search_trademarks.
- Verify the legal status, registration date, and expiry date of a specific brand filing.
- Inspect the designated Nice goods and services classifications and their localized term descriptions.
- Extract applicant and legal representative names and country codes for IP portfolio audits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wipo/get-trademark" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"st13": "QA502023000167210"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `lang` | string | No | Label language passed to the API (the site offers en, fr, es, ...). Record text stays in its source languages. Pattern: ^[a-z]{2}$. |
| `st13` | string | Yes | ST.13 record identifier, e.g. QA502023000167210. Pattern: ^[A-Z]{2}[0-9A-Z]{8,30}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "applicants": [
    {
      "addresses": [
        {
          "city": null,
          "country_code": null,
          "language": "ar",
          "postal_code": null,
          "rasterized_only": true,
          "region": null,
          "text": null
        }
      ],
      "country_code": "US",
      "kind": null,
      "names": [
        {
          "language": "ar",
          "text": "نايك إنوفيت سي . في"
        }
      ]
    }
  ],
  "application_date": "2023-05-03",
  "application_language": "ar",
  "application_number": "QA/T/1/167210",
  "brand_names": [
    {
      "language": "ar",
      "text": "NIKE"
    }
  ],
  "correspondence": null,
  "designated_countries": [
    "QA"
  ],
  "events": [
    {
      "date": "2023-05-03",
      "gbd_kind": "Filed",
      "office_kind": "Filed"
    }
  ],
  "expiry_date": "2033-05-03",
  "goods_services": {
    "classes": [
      {
        "code": 9,
        "terms": [
          {
            "language": "ar",
            "text": "النظارات، والنظارات الشمسية، وإطار النظارات، والعدسات المخصصة للنظارات والنظارات الشمسية، وملحقات النظارات، وهي سلسلة النظارات، وحبل النظارات، وعلب النظارات ..."
          }
        ]
      }
    ],
    "classification": "Nice"
  },
  "kind": [
    "Individual"
  ],
  "logo_ids": [
    "BD34011"
  ],
  "mark_feature": "Combined",
  "observed_at_ms": 1797150531932,
  "office": "QA",
  "office_status": "Registered",
  "publication_date": "2023-06-08",
  "record_url": "https://branddb.wipo.int/en/similarname/brand/QA502023000167210",
  "registration_date": "2023-11-14",
  "registration_number": "167210",
  "representatives": [
    {
      "addresses": [
        {
          "city": null,
          "country_code": null,
          "language": "ar",
          "postal_code": null,
          "rasterized_only": true,
          "region": null,
          "text": null
        }
      ],
      "country_code": "QA",
      "kind": null,
      "names": [
        {
          "language": "ar",
          "text": "سابا وشركاهم للملكية الفكرية"
        }
      ]
    }
  ],
  "st13": "QA502023000167210",
  "status": "Registered",
  "status_date": "2023-11-14",
  "thumbnail_urls": [
    "https://images.branddb.wipo.int/brands/qatm/QA502023000167210/BD34011-th.jpg"
  ],
  "type": "TRADEMARK"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `st13` | The standard ST.13 unique identifier assigned to the trademark record. |
| `brand_names[].text` | The literal mark or brand name string in the specified language. |
| `status` | The current legal status of the mark, such as Registered. |
| `status_date` | The date when the current status took effect, formatted as YYYY-MM-DD. |
| `goods_services.classes[].code` | The Nice classification numeric class code for the covered goods or services. |
| `goods_services.classes[].terms[].text` | The localized description of goods and services covered under the associated class code. |
| `applicants[].names[].text` | The legal name of the applicant entity or individual. |
| `events[].gbd_kind` | The standardized lifecycle event category, such as Filed, Published, or Registered. |
| `thumbnail_urls[]` | Direct URL string pointing to an image thumbnail of the trademark logo. |

### Notes

- Obtain ST.13 identifiers by querying [wipo/search-trademarks](/apis/wipo/search-trademarks).
- The `st13` parameter requires an uppercase two-letter country or office code followed by 8 to 30 alphanumeric characters.
- Addresses may return null values for text fields with `rasterized_only` set to true when the filing office stores them solely as images.
- The `lang` parameter controls label localization, but original brand names and classification descriptions remain in their source languages.
- Data comes from WIPO Brand Database and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/get-trademark.json`](../../../catalog/models/wipo/get-trademark.json) · Store page: https://www.sandbase.ai/model/wipo/get-trademark
