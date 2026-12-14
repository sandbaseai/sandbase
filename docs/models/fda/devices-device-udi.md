# FDA Devices Device Udi API: pricing, parameters and code examples

`fda/devices-device-udi` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Identify a device from a UDI barcode or DI, list a brand's or company's GUDID versions and models, or link a marketed device to its 510(k) or PMA.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/devices-device-udi"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/devices-device-udi', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/devices-device-udi", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/devices-device-udi", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/devices-device-udi` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `brand` | string |  | Brand name words, matched as a phrase, e.g. Dexcom G7.  |
| `limit` | number |  | Limit.  |
| `model` | string |  | Version or model number, e.g. 9500-161.  |
| `company` | string |  | Labeler company words, e.g. Dexcom.  |
| `product_code` | string |  | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$.  |
| `device_identifier` | string |  | Device identifier, e.g. 00386270003935, or a GS1 UDI in human-readable form, e.g. (01)00386270003935(17)251031(10)1824129005.  |

## Details

This API retrieves medical device records from the FDA Global Unique Device Identification Database (GUDID). It returns device identifiers, manufacturer and brand information, model numbers, regulatory classifications, and packaging or safety labeling attributes. Queries accept parameters such as a primary device identifier (DI) or full GS1 UDI string, brand name, company name, model number, or FDA product code.

### Use cases

- Identify a medical device model and manufacturer from a scanned GS1 barcode string or device identifier.
- Verify whether a marketed device is designated as single-use, prescription-only, or sterile.
- Lookup FDA product codes and classification regulations tied to a specific commercial device.
- Retrieve premarket submission identifiers like 510(k) or PMA numbers associated with a commercial model.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/devices-device-udi" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"device_identifier": "00386270003935"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `brand` | string | No | Brand name words, matched as a phrase, e.g. Dexcom G7. |
| `company` | string | No | Labeler company words, e.g. Dexcom. |
| `device_identifier` | string | No | Device identifier, e.g. 00386270003935, or a GS1 UDI in human-readable form, e.g. (01)00386270003935(17)251031(10)1824129005. |
| `limit` | number | No | Limit. |
| `model` | string | No | Version or model number, e.g. 9500-161. |
| `product_code` | string | No | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "devices": [
    {
      "brand_name": "Dexcom G7 GSS (161)",
      "catalog_number": null,
      "commercial_distribution_end_date": null,
      "commercial_distribution_status": "In Commercial Distribution",
      "company_name": "Dexcom, Inc.",
      "device_count_in_base_package": 1,
      "device_description": "G7 GSS AR Patch",
      "identifiers": [
        {
          "id": "00386270003935",
          "issuing_agency": "GS1",
          "package_status": null,
          "quantity_per_package": null,
          "type": "Primary"
        }
      ],
      "is_combination_product": false,
      "is_kit": false,
      "is_otc": false,
      "is_rx": true,
      "is_single_use": true,
      "is_sterile": true,
      "labeled_contains_natural_rubber_latex": false,
      "labeler_duns_number": "123160736",
      "mri_safety": "MR Unsafe",
      "premarket_exempt": false,
      "premarket_submissions": [],
      "primary_di": "00386270003935",
      "product_codes": [
        {
          "code": "QBJ",
          "device_class": "2",
          "name": "Integrated Continuous Glucose Monitoring System, Factory Calibrated",
          "regulation_number": "862.1355"
        }
      ],
      "public_version_date": "2025-07-14",
      "publish_date": "2023-09-12",
      "record_status": "Published",
      "source_url": "https://api.fda.gov/device/udi.json?search=identifiers.id%3A%2200386270003935%22&limit=1",
      "sterilize_before_use": false,
      "version_or_model_number": "9500-161"
    }
  ],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-01",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): Global Unique Device Identification Database, GUDID (device/udi), without GMDN...",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": null,
  "observed_at_ms": 1797263111666,
  "pagination_truncated": false,
  "production_identifiers": null,
  "skip": 0,
  "source_url": "https://api.fda.gov/device/udi.json?search=identifiers.id%3A%2200386270003935%22&sort=publish_date%3Adesc&skip=0&limit=10",
  "total_matching": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `devices[].primary_di` | The primary Device Identifier string assigned to the base package level of the medical device. |
| `devices[].brand_name` | The commercial trade or brand name of the device as listed by the labeler. |
| `devices[].company_name` | The business name of the device labeler or manufacturing organization. |
| `devices[].commercial_distribution_status` | The marketing status of the device, such as 'In Commercial Distribution'. |
| `devices[].is_rx` | A boolean indicating whether the device is labeled for prescription use only. |
| `devices[].mri_safety` | The MRI safety status labeling for the device, such as 'MR Unsafe' or 'MR Conditional'. |
| `devices[].product_codes[].code` | The three-letter FDA product code classifying the medical device. |
| `devices[].product_codes[].device_class` | The FDA regulatory risk classification for the device, returned as a string such as '1', '2', or '3'. |
| `devices[].publish_date` | The date the record was first published to the GUDID, in YYYY-MM-DD format. |
| `total_matching` | The total number of GUDID device records matching the query parameters. |

### Notes

- Accepts either a 14-digit numeric DI or a full human-readable GS1 UDI string containing application identifiers such as (01), (17), or (10).
- Pagination is handled using the `limit` and `skip` parameters, with `next_skip` providing the offset for the following page.
- GMDN nomenclature terms are omitted due to licensing restrictions.
- Use [fda/devices-device-classifications](/apis/fda/devices-device-classifications) to inspect product code regulations, or [fda/adverse-events-device-events](/apis/fda/adverse-events-device-events) to research MDR reports citing a specific UDI-DI.
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/devices-device-udi.json`](../../../catalog/models/fda/devices-device-udi.json) · Store page: https://www.sandbase.ai/model/fda/devices-device-udi
