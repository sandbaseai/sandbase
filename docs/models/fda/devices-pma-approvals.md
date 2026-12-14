# FDA Devices Pma Approvals API: pricing, parameters and code examples

`fda/devices-pma-approvals` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Class III device approvals: a PMA's supplement history (pma_number P160048), PMA approvals for a device, applicant or product code in a period, or what a supplement changed.

## Pricing

- **$0.01 per call** (USD)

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

Search FDA's premarket approval (PMA) database through openFDA: originals and supplements with PMA and supplement number, applicant, trade and generic name, product code, device class, advisory committee, supplement type and reason, dates received and decided, decision code and the approval order statement. Newest decision first.

### When to use

Class III device approvals: a PMA's supplement history (pma_number P160048), PMA approvals for a device, applicant or product code in a period, or what a supplement changed. Use device_clearances for 510(k)s, device_classifications for what a product code is, device_udi for marketed versions and models, and device_events for reports on a device.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "approvals": [
    {
      "advisory_committee": "Clinical Chemistry",
      "applicant": "Senseonics, Incorporated",
      "approval_order_statement": "Approval of the revised protocol for the post-approval study (PAS) protocol.",
      "date_received": "2026-02-23",
      "decision_code": "APPR",
      "decision_date": "2026-03-19",
      "device_class": "3",
      "device_name": "Continuous Glucose Monitor, Implanted, Adjunctive Use",
      "docket_number": null,
      "expedited_review": false,
      "generic_name": "Continuous glucose monitor, implanted, adjunctive use",
      "pma_number": "P160048",
      "product_code": "QCD",
      "source_url": "https://api.fda.gov/device/pma.json?search=pma_number%3AP160048+AND+supplement_number%3AS031&limit=1",
      "supplement_number": "S031",
      "supplement_reason": "Postapproval Study Protocol",
      "supplement_type": "Normal 180 Day Track No User Fee",
      "trade_name": "Eversense® Continuous Glucose Monitoring System"
    }
  ],
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-10-19",
  "license": {
    "attribution": "Data provided by the U.S. Food and Drug Administration (https://open.fda.gov): Premarket approvals (device/pma). Use does not imply FDA endorsement.",
    "name": "Public domain (CC0 1.0 Universal)",
    "url": "https://open.fda.gov/license/"
  },
  "next_skip": null,
  "observed_at_ms": 1793395070803,
  "pagination_truncated": false,
  "skip": 0,
  "source_url": "https://api.fda.gov/device/pma.json?search=pma_number%3AP160048&sort=decision_date%3Adesc&skip=0&limit=50",
  "total_matching": 29
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/devices-pma-approvals.json`](../../../catalog/models/fda/devices-pma-approvals.json) · Store page: https://www.sandbase.ai/model/fda/devices-pma-approvals
