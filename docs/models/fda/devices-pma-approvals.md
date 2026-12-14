# FDA Devices Pma Approvals API: pricing, parameters and code examples

`fda/devices-pma-approvals` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Class III device approvals: a PMA's supplement history (pma_number P160048), PMA approvals for a device, applicant or product code in a period, or what a supplement changed.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/devices-pma-approvals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/devices-pma-approvals', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/devices-pma-approvals", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/devices-pma-approvals", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/devices-pma-approvals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `device` | string |  | Trade or generic name words, matched as a phrase, e.g. continuous glucose monitor.  |
| `applicant` | string |  | Applicant words, e.g. Senseonics.  |
| `decided_to` | string |  | Latest decision date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `pma_number` | string |  | PMA number, e.g. P160048; add a supplement, e.g. P160048/S031, for one supplement. Pattern: ^ *[A-Za-z]? *[0-9]{6} *(/? *[Ss] *[0-9]{3})? *$.  |
| `submission` | string |  | original: only original PMAs; supplement: only supplements.  |
| `decided_from` | string |  | Earliest decision date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `product_code` | string |  | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$.  |

## Details

This API retrieves FDA Premarket Approval (PMA) records for Class III medical devices, covering original approvals and post-approval supplements. Users can query the database using parameters such as PMA number, applicant name, FDA product code, device keywords, and decision date ranges. Results are sorted with the most recent regulatory decisions first.

### Use cases

- Track the full regulatory supplement history and manufacturing changes for an approved PMA number.
- Monitor newly approved Class III medical devices across specific FDA advisory committees or product codes.
- Review applicant-specific PMA portfolios and approval timelines over a specified date range.
- Identify approved modifications to device labeling, shelf-life, or components via approval order statements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/devices-pma-approvals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `applicant` | string | No | Applicant words, e.g. Senseonics. |
| `decided_from` | string | No | Earliest decision date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `decided_to` | string | No | Latest decision date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `device` | string | No | Trade or generic name words, matched as a phrase, e.g. continuous glucose monitor. |
| `limit` | number | No | Limit. |
| `pma_number` | string | No | PMA number, e.g. P160048; add a supplement, e.g. P160048/S031, for one supplement. Pattern: ^ *[A-Za-z]? *[0-9]{6} *(/? *[Ss] *[0-9]{3})? *$. |
| `product_code` | string | No | Three-letter FDA product code, e.g. QBJ. Pattern: ^ *[A-Za-z]{3} *$. |
| `skip` | number | No | Skip. |
| `submission` | string | No | original: only original PMAs; supplement: only supplements. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "approvals": [
    {
      "advisory_committee": "Physical Medicine",
      "applicant": "Mobia Medical, Inc.",
      "approval_order_statement": "approval for extension to the shelf-life of the Paired Vagus Nerve Stimulator (VNS) Implantable Lead from 1 year to 3 years.",
      "date_received": "2025-12-04",
      "decision_code": "APPR",
      "decision_date": "2026-11-27",
      "device_class": "3",
      "device_name": "Stimulator, Autonomic Nerve, Implanted For Stroke Rehabilitation",
      "docket_number": null,
      "expedited_review": false,
      "generic_name": "Stimulator, autonomic nerve, implanted for stroke rehabilitation",
      "pma_number": "P210007",
      "product_code": "QPY",
      "source_url": "https://api.fda.gov/device/pma.json?search=pma_number%3AP210007+AND+supplement_number%3AS009&limit=1",
      "supplement_number": "S009",
      "supplement_reason": "Change Design/Components/Specifications/Material",
      "supplement_type": "Real-Time Process",
      "trade_name": "Paired VNS Implantable Lead"
    }
  ],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-11-30",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): Premarket approvals (device/pma). Use does not imply FDA endorsement.",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": 25,
  "observed_at_ms": 1797196926646,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://api.fda.gov/device/pma.json?sort=decision_date%3Adesc&skip=0&limit=25",
  "total_matching": 57624
}
```

### Response fields

| Field | Meaning |
|---|---|
| `approvals[]` | List of matching PMA approval and supplement records. |
| `approvals[].pma_number` | Base premarket approval tracking identifier assigned by the FDA, such as P210007. |
| `approvals[].supplement_number` | Supplement tracking identifier for modifications following the original approval, such as S009. |
| `approvals[].trade_name` | Commercial trade name of the approved device. |
| `approvals[].applicant` | Company or entity holding the device premarket approval. |
| `approvals[].product_code` | Three-letter FDA product code classifying the device type, such as QPY or LMH. |
| `approvals[].decision_date` | FDA action date formatted as YYYY-MM-DD. |
| `approvals[].approval_order_statement` | Summary statement describing the specific scope or modification approved in the filing. |
| `next_skip` | Offset integer to pass into the skip parameter for fetching the next page of records. |
| `total_matching` | Total count of records satisfying the query criteria across all pages. |

### Notes

- Filter queries to original applications or post-approval changes using the `submission` parameter set to either `original` or `supplement`.
- Date filters (`decided_from` and `decided_to`) require the `YYYY-MM-DD` format, and PMA numbers accept base IDs like `P160048` or full supplement codes like `P160048/S031`.
- To look up 510(k) clearances rather than Class III PMAs, use [fda/records-device-clearances](/apis/fda/records-device-clearances), or look up device adverse events using [fda/adverse-events-device-events](/apis/fda/adverse-events-device-events).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/devices-pma-approvals.json`](../../../catalog/models/fda/devices-pma-approvals.json) · Store page: https://www.sandbase.ai/model/fda/devices-pma-approvals
