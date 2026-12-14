# FDA Devices Device Classifications API: pricing, parameters and code examples

`fda/devices-device-classifications` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

What a product code means and how it is regulated, which product codes a regulation covers, or the class III codes for a device type.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/devices-device-classifications"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/devices-device-classifications', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/devices-device-classifications", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/devices-device-classifications", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/devices-device-classifications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `device` | string |  | Device name words, matched as a phrase, e.g. glucose monitor.  |
| `specialty` | string |  | Medical specialty words, e.g. Clinical Chemistry or Cardiovascular.  |
| `device_class` | string |  | Device class.  |
| `product_code` | string |  | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$.  |
| `regulation_number` | string |  | 21 CFR regulation number, e.g. 862.1355. Pattern: ^ *[0-9]{3}\.[0-9]{1,4} *$.  |

## Details

This API queries the FDA medical device product classification database to return device definitions, regulatory classes, medical specialties, and premarket submission pathways. Users can filter by three-letter product codes, 21 CFR regulation numbers, device classes, device names, or medical specialties.

### Use cases

- Identify whether a medical device requires a 510(k), PMA, or is exempt from premarket notification.
- Lookup all FDA product codes governed under a specific 21 CFR regulation number.
- Filter for high-risk Class 3 medical devices within a designated medical specialty.
- Determine regulatory flags including implant status, life-sustaining designation, and GMP exemption for a product code.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/devices-device-classifications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `device` | string | No | Device name words, matched as a phrase, e.g. glucose monitor. |
| `device_class` | string | No | Device class. |
| `limit` | number | No | Limit. |
| `product_code` | string | No | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$. |
| `regulation_number` | string | No | 21 CFR regulation number, e.g. 862.1355. Pattern: ^ *[0-9]{3}\.[0-9]{1,4} *$. |
| `skip` | number | No | Skip. |
| `specialty` | string | No | Medical specialty words, e.g. Clinical Chemistry or Cardiovascular. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "classifications": [
    {
      "definition": "A PMA or notice of completion of a PDP is required to be filed with the Food and Drug Administration on or before September 21, 2004, for any indwelling bloo...",
      "device_class": "3",
      "device_name": "Analyzer, Oxyhemoglobin Concentration, Blood-Phase, Indwelling",
      "gmp_exempt": false,
      "implant": false,
      "life_sustaining": false,
      "medical_specialty": "Anesthesiology",
      "product_code": "JED",
      "regulation_number": "868.1120",
      "review_panel": "AN",
      "source_url": "https://api.fda.gov/device/classification.json?search=product_code%3AJED&limit=1",
      "submission_type": "PMA",
      "summary_malfunction_reporting": "Eligible",
      "third_party_review": false,
      "unclassified_reason": null
    }
  ],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-11-30",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): Product classification database (device/classification). Use does not imply FD...",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": 25,
  "observed_at_ms": 1797196925429,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://api.fda.gov/device/classification.json?skip=0&limit=25",
  "total_matching": 7106
}
```

### Response fields

| Field | Meaning |
|---|---|
| `classifications[].product_code` | The three-letter FDA product code assigned to the medical device category. |
| `classifications[].device_name` | The generic name designated by the FDA for the device classification. |
| `classifications[].device_class` | The regulatory class assigned to the device, such as '1', '2', '3', 'U' (unclassified), 'N' (not classified), or 'F' (HDE). |
| `classifications[].regulation_number` | The corresponding Title 21 Code of Federal Regulations (CFR) citation number, formatted like '868.1120'. |
| `classifications[].submission_type` | The standard premarket submission pathway required, such as '510(k)' or 'PMA'. |
| `classifications[].medical_specialty` | The clinical medical specialty area overseeing the device, such as 'Anesthesiology' or 'Dental'. |
| `classifications[].review_panel` | The two-letter code for the FDA advisory review panel handling the device category. |
| `classifications[].third_party_review` | Boolean flag indicating whether the device type is eligible for review by accredited third-party organizations. |
| `total_matching` | The total count of device classifications matching the query criteria. |

### Notes

- Product codes must be exactly three letters (e.g., 'QBJ'), and regulation numbers must match the standard 21 CFR decimal format (e.g., '862.1355').
- Pagination is controlled using the 'limit' and 'skip' parameters, with 'next_skip' indicating the offset for subsequent pages.
- The returned 'product_code' can be used as a join key across [fda/records-device-clearances](/apis/fda/records-device-clearances) and [fda/devices-pma-approvals](/apis/fda/devices-pma-approvals).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/devices-device-classifications.json`](../../../catalog/models/fda/devices-device-classifications.json) · Store page: https://www.sandbase.ai/model/fda/devices-device-classifications
