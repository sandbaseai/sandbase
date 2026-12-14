# FDA Adverse Events Device Events API: pricing, parameters and code examples

`fda/adverse-events-device-events` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Post-market device safety: reports for a device or manufacturer in a period, deaths or injuries reported with a device, which problems are reported most (count_by), or one report by MDR key or report number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/adverse-events-device-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/adverse-events-device-events', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/adverse-events-device-events", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/adverse-events-device-events", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/adverse-events-device-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Words that must all appear in the narratives; wrap a phrase in double quotes, e.g. "sensor error" adhesive.  |
| `device` | string |  | Brand or generic name words, matched as a phrase, e.g. Dexcom G7 or insulin pump.  |
| `count_by` | string |  | Return counts of matching reports by this field instead of reports; limit caps the number of terms (not months), and skip must be 0.  |
| `report_id` | string |  | MDR report key, e.g. 23938785, or report number, e.g. 3004753838-2025-353233.  |
| `event_type` | string |  | Event type.  |
| `received_to` | string |  | Latest date FDA received the report, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `manufacturer` | string |  | Device manufacturer words, e.g. Medtronic.  |
| `product_code` | string |  | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$.  |
| `received_from` | string |  | Earliest date FDA received the report, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API searches the FDA Manufacturer and User Facility Device Experience (MAUDE) database for post-market medical device adverse event and malfunction reports. It accepts filters such as device brand or generic name, manufacturer, product code, event type, date ranges, narrative search terms, or specific report identifiers. Results are sorted newest first by date received, or can be aggregated into summary counts using the count_by parameter.

### Use cases

- Audit death and serious injury reports associated with a specific device model or brand name.
- Monitor incoming malfunction reports submitted for a particular manufacturer within a specified date range.
- Aggregate reported product or patient problems across a three-letter FDA product code using the count_by feature.
- Retrieve the full details and device metadata for a specific adverse event using an MDR report key or report number.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/adverse-events-device-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count_by` | string | No | Return counts of matching reports by this field instead of reports; limit caps the number of terms (not months), and skip must be 0. |
| `device` | string | No | Brand or generic name words, matched as a phrase, e.g. Dexcom G7 or insulin pump. |
| `event_type` | string | No | Event type. |
| `limit` | number | No | Limit. |
| `manufacturer` | string | No | Device manufacturer words, e.g. Medtronic. |
| `product_code` | string | No | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$. |
| `query` | string | No | Words that must all appear in the narratives; wrap a phrase in double quotes, e.g. "sensor error" adhesive. |
| `received_from` | string | No | Earliest date FDA received the report, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `received_to` | string | No | Latest date FDA received the report, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `report_id` | string | No | MDR report key, e.g. 23938785, or report number, e.g. 3004753838-2025-353233. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_by": null,
  "counts": [],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-09",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): MAUDE medical device adverse event reports (device/event). Use does not imply ...",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": 10,
  "observed_at_ms": 1797196927825,
  "pagination_truncated": false,
  "reports": [
    {
      "adverse_event": false,
      "date_of_event": "2026-11-01",
      "date_received": "2026-11-30",
      "devices": [
        {
          "brand_name": "Omnipod 5 Pods",
          "catalog_number": "POD-OMNI-I1-6720",
          "device_class": "2",
          "device_name": "Alternate Controller Enabled Insulin Infusion Pump",
          "generic_name": "Omnipod 5 Pods",
          "lot_number": "PR1U07192611",
          "manufacturer": "Insulet Corporation",
          "model_number": "PT-001662",
          "operator": "LAY USER/PATIENT",
          "product_code": "QFG",
          "regulation_number": "880.5730",
          "udi_di": "20385083000579"
        }
      ],
      "event_description": null,
      "event_type": "Malfunction",
      "manufacturer_narrative": null,
      "patient_outcomes": [],
      "patient_problems": [
        "No Clinical Signs, Symptoms or Conditions"
      ],
      "premarket_number": "K231826",
      "product_problem": true,
      "product_problems": [
        "Premature Activation"
      ],
      "remedial_actions": [],
      "report_key": "51500739",
      "report_number": "3014585508-2026-88325",
      "report_source": "Manufacturer report",
      "report_types": [
        "Initial submission"
      ],
      "source_types": [
        "Consumer"
      ],
      "source_url": "https://api.fda.gov/device/event.json?search=mdr_report_key%3A%2251500739%22&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/device/event.json?sort=date_received%3Adesc&skip=0&limit=10",
  "total_matching": 27115485
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_matching` | Total number of medical device reports matching the search criteria. |
| `reports[].report_key` | FDA internal MDR report key identifying the individual report. |
| `reports[].report_number` | MDR report identifier assigned by the reporting entity or manufacturer. |
| `reports[].event_type` | Classification of the adverse event, such as Malfunction, Injury, or Death. |
| `reports[].date_received` | Date the report was received by the FDA, formatted as YYYY-MM-DD. |
| `reports[].date_of_event` | Date the adverse incident or malfunction took place, formatted as YYYY-MM-DD. |
| `reports[].devices[].brand_name` | Commercial brand name of the medical device involved in the report. |
| `reports[].devices[].product_code` | Three-letter FDA product classification code for the device. |
| `reports[].devices[].udi_di` | Unique Device Identifier Device Identifier (UDI-DI) string for the device. |
| `reports[].product_problems[]` | Specific device malfunction or performance problem terms assigned to the report. |

### Notes

- Dates for received_from and received_to must be provided in YYYY-MM-DD format, and product_code requires a three-letter alphabetic string.
- When using count_by to aggregate data, skip must be set to 0, and the response populates the counts array instead of reports.
- MAUDE records contain unconfirmed submissions; to review clearance documentation or device recalls, use [fda/records-device-clearances](/apis/fda/records-device-clearances) and [fda/records-device-recalls](/apis/fda/records-device-recalls).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/adverse-events-device-events.json`](../../../catalog/models/fda/adverse-events-device-events.json) · Store page: https://www.sandbase.ai/model/fda/adverse-events-device-events
