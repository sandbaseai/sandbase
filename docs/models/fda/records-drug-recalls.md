# FDA Records Drug Recalls API: pricing, parameters and code examples

`fda/records-drug-recalls` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search drug enforcement recall records, including classification, reason and recall status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-recalls"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-recalls', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-recalls", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-recalls", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-drug-recalls` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

Search drug enforcement recall records, including classification, reason and recall status. Search product_description, recalling_firm or report_date, or resolve a recall_number using record_id.

### When to use

Search drug enforcement recall records, including classification, reason and recall status. Search product_description, recalling_firm or report_date, or resolve a recall_number using record_id.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-recalls" \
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
  "dataset": "drug_recalls",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-02",
  "next_skip": 5,
  "observed_at_ms": 1797196919784,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "address_1": "4625 N University St",
        "address_2": "N/A",
        "center_classification_date": "20151117",
        "city": "Peoria",
        "classification": "Class II",
        "code_info": "Lot #: 072915, Exp 10/29/2015",
        "country": "United States",
        "distribution_pattern": "Nationwide",
        "event_id": "72241",
        "initial_firm_notification": "Letter",
        "openfda": {},
        "postal_code": "61614-5828",
        "product_description": "Progesterone 100 mg/mL in Corn Oil Injection, 2 mL vials, Rx only, Essential Wellness PHARMACY, 4625 N. University, Peoria, IL 61614.",
        "product_quantity": "1 vial",
        "product_type": "Drugs",
        "reason_for_recall": "Lack of Assurance of Sterility:  A recall of all compounded sterile preparations within expiry is being initiated due to observations associated with poor st...",
        "recall_initiation_date": "20150903",
        "recall_number": "D-321-2016",
        "recalling_firm": "Kalman Health & Wellness, Inc. dba Essential Wellness Pharma",
        "report_date": "20151125",
        "state": "IL",
        "status": "Terminated",
        "termination_date": "20171229",
        "voluntary_mandated": "Voluntary: Firm initiated"
      },
      "record_id": "D-321-2016",
      "source_url": "https://api.fda.gov/drug/enforcement.json?search=recall_number%3A%22D-321-2016%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/enforcement.json?skip=0&limit=5",
  "total_matching": 18205
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-recalls.json`](../../../catalog/models/fda/records-drug-recalls.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-recalls
