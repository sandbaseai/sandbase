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

Look up FDA's medical device product classification database through openFDA: product code, device name, device class (1, 2, 3, U unclassified, N not classified, F HDE), 21 CFR regulation number and definition, medical specialty and review panel, the premarket path the code needs (510(k), PMA, 510(k) exempt or Contact ODE), and implant, life-sustaining, GMP-exempt, third-party review and summary malfunction reporting flags.

### When to use

What a product code means and how it is regulated, which product codes a regulation covers, or the class III codes for a device type. Product codes join device_events, device_clearances, pma_approvals and device_udi.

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

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/devices-device-classifications.json`](../../../catalog/models/fda/devices-device-classifications.json) · Store page: https://www.sandbase.ai/model/fda/devices-device-classifications
