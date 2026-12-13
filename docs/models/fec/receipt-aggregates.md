# FEC Receipt Aggregates API: pricing, parameters and code examples

`fec/receipt-aggregates` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Where a committee's individual money comes from: small versus large donors, top states or top employers.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/receipt-aggregates", "by": "size", "committee_id": "C00500843"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/receipt-aggregates', {'by': 'size', 'committee_id': 'C00500843'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/receipt-aggregates", {
  "by": "size",
  "committee_id": "C00500843"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/receipt-aggregates", sandbase.Params{
	"by": "size",
	"committee_id": "C00500843",
})
```

Same call via the path form: `POST /v1/api/fec/receipt-aggregates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `by` | string | yes | size, state or employer.  |
| `page` | number |  | 1-based page; pass the previous next_page with the same filters.  |
| `cycle` | number |  | Two-year election cycle, named by its even year: 2024 covers 2023-2024.  |
| `state` | string |  | by=state only: one state. Pattern: ^[A-Za-z]{2}$.  |
| `employer` | string |  | by=employer only: employer name search. Pattern: \S.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `committee_id` | string | yes | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$.  |

## Details

Aggregated individual contributions to one committee for a cycle, by contribution size (five buckets; the $200-and-under bucket includes unitemized money), by contributor state, or by contributor employer: total dollars and contribution count per bucket. Aggregates only; no contributor names.

### When to use

Where a committee's individual money comes from: small versus large donors, top states or top employers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/receipt-aggregates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"by": "size", "committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `by` | string | Yes | size, state or employer. |
| `committee_id` | string | Yes | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$. |
| `cycle` | number | No | Two-year election cycle, named by its even year: 2024 covers 2023-2024. |
| `employer` | string | No | by=employer only: employer name search. Pattern: \S. |
| `page` | number | No | 1-based page; pass the previous next_page with the same filters. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `state` | string | No | by=state only: one state. Pattern: ^[A-Za-z]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_page": 2,
  "observed_at_ms": 1797128242440,
  "page": 1,
  "per_page": 10,
  "records": [
    {
      "committee_id": "C00500843",
      "count": null,
      "cycle": 2024,
      "size": 0,
      "total": 7356111.21
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/schedules/schedule_a/by_size/?committee_id=C00500843&sort=size&page=1&per_page=10",
  "total_count": 40,
  "total_pages": 4
}
```

### Notes

- Data comes from FEC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/receipt-aggregates.json`](../../../catalog/models/fec/receipt-aggregates.json) · Store page: https://www.sandbase.ai/model/fec/receipt-aggregates
