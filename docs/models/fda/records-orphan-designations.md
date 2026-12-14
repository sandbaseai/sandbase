# FDA Records Orphan Designations API: pricing, parameters and code examples

`fda/records-orphan-designations` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find orphan designations for a disease or drug, a sponsor's orphan programs, orphan approvals in a time window, or when a drug's orphan exclusivity ends.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-orphan-designations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-orphan-designations', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-orphan-designations", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-orphan-designations", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-orphan-designations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `status` | string |  | designated: no orphan approval yet; approved: approved for the orphan indication; withdrawn_or_revoked: designation withdrawn or revoked. Combine with product, sponsor, designation or a date.  |
| `product` | string |  | Generic or trade name words, e.g. pembrolizumab or Keytruda.  |
| `sponsor` | string |  | Sponsor name words, e.g. Vertex.  |
| `approved_to` | string |  | Latest orphan approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `designation` | string |  | Disease or condition words in the designation, e.g. amyotrophic lateral sclerosis or Duchenne.  |
| `approved_from` | string |  | Earliest orphan approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `designated_to` | string |  | Latest designation date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `designated_from` | string |  | Earliest designation date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Search FDA orphan drug designations and orphan approvals in the Office of Orphan Products Development database by product (generic or trade name), sponsor, designated disease or condition, designation dates, approval dates and status. Each designation has its text and date, sponsor and country, status, withdrawal date and every orphan approval with approved indication, exclusivity end date and exclusivity-protected indication. Newest designation first, or newest approval first when filtered by approval dates; with approval dates, approvals lists only those in the window.

### When to use

Find orphan designations for a disease or drug, a sponsor's orphan programs, orphan approvals in a time window, or when a drug's orphan exclusivity ends. Words match at word starts, so ALS does not match metals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-orphan-designations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `approved_from` | string | No | Earliest orphan approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `approved_to` | string | No | Latest orphan approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `designated_from` | string | No | Earliest designation date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `designated_to` | string | No | Latest designation date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `designation` | string | No | Disease or condition words in the designation, e.g. amyotrophic lateral sclerosis or Duchenne. |
| `limit` | number | No | Limit. |
| `product` | string | No | Generic or trade name words, e.g. pembrolizumab or Keytruda. |
| `skip` | number | No | Skip. |
| `sponsor` | string | No | Sponsor name words, e.g. Vertex. |
| `status` | string | No | designated: no orphan approval yet; approved: approved for the orphan indication; withdrawn_or_revoked: designation withdrawn or revoked. Combine with product, sponsor, designation or a date. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "designations": [
    {
      "approvals": [],
      "designation": "treatment of amyotrophic lateral sclerosis",
      "designation_date": "2025-10-17",
      "designation_id": "1100225",
      "generic_name": "allogeneic, cord blood-derived T regulatory cells that express neurotrophic homing markers",
      "source_url": "https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=1100225",
      "sponsor": "Cellenkos Inc",
      "sponsor_country": "United States",
      "status": "designated",
      "trade_name": null,
      "withdrawn_or_revoked_date": null
    }
  ],
  "next_skip": 5,
  "observed_at_ms": 1793379826034,
  "skip": 0,
  "source_url": "https://www.accessdata.fda.gov/scripts/opdlisting/oopd/",
  "total_matching": 13
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-orphan-designations.json`](../../../catalog/models/fda/records-orphan-designations.json) · Store page: https://www.sandbase.ai/model/fda/records-orphan-designations
