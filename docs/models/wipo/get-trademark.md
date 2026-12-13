# WIPO Brand Database Get Trademark API: pricing, parameters and code examples

`wipo/get-trademark` · data API · WIPO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_trademarks, with a result's st13.

## Pricing

- **$0.01 per call** (USD)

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

One trademark record by its ST.13 identifier (GET /doc): mark text, office and designated territories, status with status date, application / registration / publication / expiry dates, goods and services per Nice class with terms in the record's languages, applicants and representatives with country and address (addresses the office publishes only as images are flagged, not transcribed), prosecution events, logo ids.

### When to use

After search_trademarks, with a result's st13.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1791012824410,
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

### Notes

- Data comes from WIPO Brand Database through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wipo/get-trademark.json`](../../../catalog/models/wipo/get-trademark.json) · Store page: https://www.sandbase.ai/model/wipo/get-trademark
