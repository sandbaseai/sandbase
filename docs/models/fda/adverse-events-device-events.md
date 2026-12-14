# FDA Adverse Events Device Events API: pricing, parameters and code examples

`fda/adverse-events-device-events` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Post-market device safety: reports for a device or manufacturer in a period, deaths or injuries reported with a device, which problems are reported most (count_by), or one report by MDR key or report number.

## Pricing

- **$0.01 per call** (USD)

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

Search MAUDE, FDA's database of medical device reports (adverse events and malfunctions), through openFDA. One row per report: MDR report key and number, dates received and of the event, event type (death, injury, malfunction, other), report source, the devices involved (brand, generic name, manufacturer, model, lot, product code, device class, UDI-DI), product and patient problems, patient outcomes, remedial actions, the event description and the manufacturer narrative. Newest received first. With count_by it returns counts instead of reports: by event type, product problem, patient problem, manufacturer, brand name, product code or month received. Names, addresses and phone numbers of reporters and contacts are left out.

### When to use

Post-market device safety: reports for a device or manufacturer in a period, deaths or injuries reported with a device, which problems are reported most (count_by), or one report by MDR key or report number. MAUDE reports are unverified and cannot show that a device caused an event or how often events happen. Use device_recalls for recalls, device_clearances for 510(k)s, pma_approvals for PMAs, device_udi to identify a device from its UDI, and drug_events for drug adverse events.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_by": "event_type",
  "counts": [
    {
      "count": 220783,
      "term": "Malfunction"
    }
  ],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-10-13",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): MAUDE medical device adverse event reports (device/event). Use does not imply ...",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": null,
  "observed_at_ms": 1793395070796,
  "pagination_truncated": false,
  "reports": [],
  "skip": 0,
  "source_url": "https://api.fda.gov/device/event.json?search=%28device.brand_name%3A%22Dexcom+G7%22+OR+device.generic_name%3A%22Dexcom+G7%22%29+AND+date_received%3A%5B202601...",
  "total_matching": 226057
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/adverse-events-device-events.json`](../../../catalog/models/fda/adverse-events-device-events.json) · Store page: https://www.sandbase.ai/model/fda/adverse-events-device-events
