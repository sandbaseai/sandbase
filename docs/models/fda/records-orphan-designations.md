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

This API returns FDA orphan drug designations and approval records from the Office of Orphan Products Development database. Users can query designations by product name, sponsor, disease or condition, status, and designation or approval date windows. Each record details the designated condition, sponsor information, current status, and any associated FDA orphan approvals.

### Use cases

- Find all orphan designations and candidate therapies for a specific rare disease.
- Track active and historical orphan drug development programs for a given sponsor.
- Monitor orphan approvals granted within a specific date range.
- Check when orphan exclusivity periods end for approved indications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-orphan-designations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"designation": "amyotrophic lateral sclerosis"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "designations": [
    {
      "approvals": [],
      "designation": "treatment of amyotrophic lateral sclerosis",
      "designation_date": "2026-09-08",
      "designation_id": "1141026",
      "generic_name": "stem cell-derived protein complex derived from the secretome of human mesenchymal stem cells",
      "source_url": "https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=1141026",
      "sponsor": "Darwin Origin (Hubei) Biopharmaceutical Co., Ltd.",
      "sponsor_country": "China",
      "status": "designated",
      "trade_name": null,
      "withdrawn_or_revoked_date": null
    }
  ],
  "next_skip": 25,
  "observed_at_ms": 1797263109366,
  "skip": 0,
  "source_url": "https://www.accessdata.fda.gov/scripts/opdlisting/oopd/",
  "total_matching": 155
}
```

### Response fields

| Field | Meaning |
|---|---|
| `designations[]` | List of orphan designation records matching the query parameters. |
| `designations[].designation` | The specific rare disease or condition covered by the orphan designation. |
| `designations[].designation_date` | Date the orphan designation was officially granted, in YYYY-MM-DD format. |
| `designations[].designation_id` | Unique numeric identifier assigned by the FDA to the designation record. |
| `designations[].generic_name` | Generic or chemical description of the drug or biological product. |
| `designations[].sponsor` | Name of the sponsor organization holding the designation. |
| `designations[].status` | Current status of the designation, such as designated, approved, or withdrawn_or_revoked. |
| `total_matching` | Total number of designations in the database that match the search criteria. |
| `next_skip` | The skip offset value to supply in the next request to fetch the subsequent page of results. |

### Notes

- Date filter parameters (designated_from, designated_to, approved_from, and approved_to) must follow the YYYY-MM-DD format.
- Text search filters match at the beginning of words, so searching for "ALS" will not match terms like "metals".
- Results are ordered with the newest designation first, or newest approval first when filtering by approval dates.
- For general prescription drug approvals and regulatory history, see [fda/records-drug-applications](/apis/fda/records-drug-applications) or [fda/records-orange-book](/apis/fda/records-orange-book).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-orphan-designations.json`](../../../catalog/models/fda/records-orphan-designations.json) · Store page: https://www.sandbase.ai/model/fda/records-orphan-designations
