# FDA Records Food Recalls API: pricing, parameters and code examples

`fda/records-food-recalls` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search food enforcement recall records and resolve a recall_number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-food-recalls"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-food-recalls', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-food-recalls", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-food-recalls", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-food-recalls` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

Search food enforcement recall records and resolve a recall_number. Source recall status and affected product descriptions are preserved.

### When to use

Search food enforcement recall records and resolve a recall_number. Source recall status and affected product descriptions are preserved.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-food-recalls" \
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
  "dataset": "food_recalls",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-02",
  "next_skip": 5,
  "observed_at_ms": 1797196922342,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "address_1": "4131 SW 47th Ave Ste 1403",
        "address_2": "",
        "center_classification_date": "20161025",
        "city": "Davie",
        "classification": "Class II",
        "code_info": "UPC No. 632687615989; Lot No. 30661601, Exp. Date 05/2018.",
        "country": "United States",
        "distribution_pattern": "FL, MI, MS, and OH.",
        "event_id": "75272",
        "initial_firm_notification": "Letter",
        "more_code_info": "",
        "openfda": {},
        "postal_code": "33314-4036",
        "product_description": "CytoDetox, Hydrolyzed Clinoptilolite Fragments, 1 oz./30 mL, OTC Non-Sterile.  Dietary supplement.",
        "product_quantity": "1,990 bottles",
        "product_type": "Food",
        "reason_for_recall": "Recall initiated as a precautionary measure due to potential risk of product contamination with Burkholderia cepacia.",
        "recall_initiation_date": "20160808",
        "recall_number": "F-0276-2017",
        "recalling_firm": "Pharmatech LLC",
        "report_date": "20161102",
        "state": "FL",
        "status": "Terminated",
        "termination_date": "20240923",
        "voluntary_mandated": "Voluntary: Firm initiated"
      },
      "record_id": "F-0276-2017",
      "source_url": "https://api.fda.gov/food/enforcement.json?search=recall_number%3A%22F-0276-2017%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/food/enforcement.json?skip=0&limit=5",
  "total_matching": 29673
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-food-recalls.json`](../../../catalog/models/fda/records-food-recalls.json) · Store page: https://www.sandbase.ai/model/fda/records-food-recalls
