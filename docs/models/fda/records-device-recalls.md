# FDA Records Device Recalls API: pricing, parameters and code examples

`fda/records-device-recalls` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search medical device enforcement recall records and resolve a recall_number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-device-recalls"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-device-recalls', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-device-recalls", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-device-recalls", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-device-recalls` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

This API retrieves medical device enforcement recall records from the FDA. Users can search records using openFDA query syntax, look up a specific record by its recall identifier, or paginate through the default dataset using limit and skip parameters. Each result includes the recall reason, enforcement status, risk classification, affected product details, and recalling firm information.

### Use cases

- Look up the enforcement status and termination date of a specific recall using its recall number.
- Identify medical device recalls categorized as Class I high-risk actions within a target date range.
- Audit a medical device manufacturer's recall history and common failure reasons.
- Track affected product lots, model numbers, and global distribution patterns for recalled equipment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-device-recalls" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `query` | string | No | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are preserved. Mutually exclusive with record_id. Omit both to browse source default order. |
| `record_id` | string | No | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "device_recalls",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-02",
  "next_skip": 5,
  "observed_at_ms": 1797196915649,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "address_1": "15 Hampshire St",
        "address_2": "",
        "center_classification_date": "20230811",
        "city": "Mansfield",
        "classification": "Class I",
        "code_info": "GTIN: 20884521128009  LOT Numbers: 2200400154",
        "country": "United States",
        "distribution_pattern": "US Nationwide - Worldwide Distribution  Foreign:  Argentina Austria Bahrain Bangladesh Belgium Brazil Brunei Darussalam Canada Cayman Islands China Costa Ric...",
        "event_id": "92660",
        "initial_firm_notification": "Letter",
        "more_code_info": "",
        "openfda": {},
        "postal_code": "02048-1113",
        "product_description": "MAHURKAR 12 Fr High Pressure Triple Lumen Acute Dialysis Catheter, 24 cm, Straight Extensions, IC Tray    REF: 8888102004HP",
        "product_quantity": "685 units",
        "product_type": "Devices",
        "reason_for_recall": "Catheter center lumen was found to have an occlusion in the tip of the catheter; the source of the occlusion an excessive MDX, a silicone-based lubricant whi...",
        "recall_initiation_date": "20230628",
        "recall_number": "Z-2372-2023",
        "recalling_firm": "Covidien LP",
        "report_date": "20230823",
        "state": "MA",
        "status": "Ongoing",
        "voluntary_mandated": "Voluntary: Firm initiated"
      },
      "record_id": "Z-2372-2023",
      "source_url": "https://api.fda.gov/device/enforcement.json?search=recall_number%3A%22Z-2372-2023%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/device/enforcement.json?skip=0&limit=5",
  "total_matching": 40740
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_matching` | The total number of enforcement recall records matching the search criteria. |
| `records[].record_id` | The unique source identifier for the recall action, matching the recall_number (e.g., Z-2372-2023). |
| `records[].data.recall_number` | The FDA-assigned recall number formatted as an alphanumeric string. |
| `records[].data.classification` | The FDA risk classification level assigned to the recall, such as Class I or Class II. |
| `records[].data.status` | The current status of the recall action, such as Ongoing or Terminated. |
| `records[].data.reason_for_recall` | The manufacturer or FDA explanation detailing why the device was recalled. |
| `records[].data.product_description` | The trade name, model details, sizes, and catalog references for the recalled device. |
| `records[].data.code_info` | Identification codes for affected inventory, including lot numbers, serial numbers, and GTIN or UDI values. |
| `records[].data.recall_initiation_date` | The date the recalling firm first initiated the recall action, formatted as YYYYMMDD. |
| `records[].data.recalling_firm` | The name of the company or facility responsible for initiating the recall. |

### Notes

- The query and record_id parameters are mutually exclusive; omit both to browse default records sorted by the source.
- Query expressions use openFDA syntax without URL encoding, requiring literal spaces around operators like AND, OR, and TO (e.g., report_date:[20250101 TO 20251231]).
- Pagination is managed through skip and limit, with next_skip indicating the offset for the following page.
- This endpoint covers enforcement recalls; for pre-market classifications and safety alerts, refer to [fda/devices-device-classifications](/apis/fda/devices-device-classifications) or [fda/adverse-events-device-events](/apis/fda/adverse-events-device-events).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-device-recalls.json`](../../../catalog/models/fda/records-device-recalls.json) · Store page: https://www.sandbase.ai/model/fda/records-device-recalls
