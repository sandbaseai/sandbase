# USPTO Trademark Status API: pricing, parameters and code examples

`uspto/trademark-status` · data API · USPTO · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a serial or registration number and need the current status and parties of the mark.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uspto/trademark-status"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('uspto/trademark-status', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("uspto/trademark-status", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "uspto/trademark-status", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/uspto/trademark-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `serial_number` | string |  | 8-digit application serial number, e.g. 99363167. Exactly one of serial_number or registration_number. Pattern: ^[0-9]{8}$.  |
| `registration_number` | string |  | US registration number, e.g. 8203243. Pattern: ^[0-9]{6,8}$.  |

## Details

Trademark Status and Document Retrieval (tsdr.uspto.gov) record for one application serial number or registration number: mark text, status code and description, key dates, owners, goods and services by class, and prosecution history.

### When to use

You have a serial or registration number and need the current status and parties of the mark.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/uspto/trademark-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `registration_number` | string | No | US registration number, e.g. 8203243. Pattern: ^[0-9]{6,8}$. |
| `serial_number` | string | No | 8-digit application serial number, e.g. 99363167. Exactly one of serial_number or registration_number. Pattern: ^[0-9]{8}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "abandon_date": null,
  "attorney_name": "Emiah Youman",
  "cancel_date": null,
  "disclaimer": null,
  "filing_date": "2025-08-28",
  "goods_and_services": [
    {
      "description": "Application service provider featuring application programming interface (API) software; Application service provider featuring application programming inter...",
      "first_use_date": "2024-04-01",
      "first_use_in_commerce_date": "2024-04-01",
      "international_classes": [
        "042"
      ],
      "status": "ACTIVE",
      "us_classes": [
        "100"
      ]
    }
  ],
  "law_office": "LAW OFFICE 122",
  "live": true,
  "mark": "FIRECRAWL",
  "mark_description": null,
  "mark_drawing_code": "4",
  "mark_drawing_description": "STANDARD CHARACTER MARK",
  "mark_image_url": "https://tmcms-docs.uspto.gov/cases/99363167/mark/large.png",
  "observed_at_ms": 1789795527678,
  "owners": [
    {
      "citizenship": "DELAWARE",
      "city": "San Francisco",
      "country": "US",
      "entity_type": "CORPORATION",
      "name": "Sideguide Technologies, Inc.",
      "party_type": "ORIGINAL APPLICANT",
      "state": "CA"
    }
  ],
  "prosecution_history": [
    {
      "code": "NRCC",
      "date": "2026-04-07",
      "description": "NOTICE OF REGISTRATION CONFIRMATION EMAILED"
    }
  ],
  "pseudo_mark": "FIRE CRAWL",
  "publication_date": "2026-02-17",
  "registration_date": "2026-04-07",
  "registration_number": "8203243",
  "serial_number": "99363167",
  "source_url": "https://tsdr.uspto.gov/#caseNumber=99363167&caseType=SERIAL_NO&searchType=statusSearch",
  "standard_character": true,
  "status_code": 700,
  "status_date": "2026-04-07",
  "status_description": "Registered.  The registration date is used to determine when post-registration maintenance documents are due.",
  "supplemental_register": false,
  "tm5_status": "LIVE/REGISTRATION/Issued and Active"
}
```

### Notes

- Data comes from USPTO and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/uspto/trademark-status.json`](../../../catalog/models/uspto/trademark-status.json) · Store page: https://www.sandbase.ai/model/uspto/trademark-status
