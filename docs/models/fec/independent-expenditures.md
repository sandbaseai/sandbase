# FEC Independent Expenditures API: pricing, parameters and code examples

`fec/independent-expenditures` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Who spent independently for or against a candidate and how much, or what a super PAC spent on which races.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/independent-expenditures"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/independent-expenditures', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/independent-expenditures", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/independent-expenditures", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fec/independent-expenditures` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort.  |
| `cycle` | number |  | Two-year election cycle, named by its even year: 2024 covers 2023-2024.  |
| `cursor` | string |  | next_cursor from the previous call. Keep the same filters and sort. Pattern: ^last_index=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){0,5}$\|^[a-z_]+=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){1,5}$.  |
| `max_date` | string |  | Latest expenditure date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `min_date` | string |  | Earliest expenditure date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `max_amount` | number |  | Maximum amount in dollars.  |
| `min_amount` | number |  | Minimum amount in dollars.  |
| `payee_name` | string |  | Payee (vendor) name search. Pattern: \S.  |
| `most_recent` | boolean |  | Only the latest version of each expenditure (excludes superseded amendments).  |
| `candidate_id` | string |  | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$.  |
| `committee_id` | string |  | Spending committee. Pattern: ^[Cc][0-9]{8}$.  |
| `support_oppose` | string |  | S support, O oppose.  |
| `candidate_party` | string |  | Three-letter FEC party code, e.g. DEM, REP, LIB, GRE, IND. Pattern: ^[A-Za-z0-9]{3}$.  |
| `candidate_office` | string |  | H House, S Senate, P President.  |
| `candidate_office_state` | string |  | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$.  |

## Details

Independent expenditures (FEC Schedule E): spending by super PACs, PACs, parties and others expressly for or against a federal candidate, with spender, candidate, support or oppose, amount, expenditure and dissemination dates, payee and purpose. Filter by spender, candidate, support/oppose, cycle, candidate office/state/party, payee, date and amount ranges; newest first or by amount.

### When to use

Who spent independently for or against a candidate and how much, or what a super PAC spent on which races.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/independent-expenditures" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `candidate_id` | string | No | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$. |
| `candidate_office` | string | No | H House, S Senate, P President. |
| `candidate_office_state` | string | No | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$. |
| `candidate_party` | string | No | Three-letter FEC party code, e.g. DEM, REP, LIB, GRE, IND. Pattern: ^[A-Za-z0-9]{3}$. |
| `committee_id` | string | No | Spending committee. Pattern: ^[Cc][0-9]{8}$. |
| `cursor` | string | No | next_cursor from the previous call. Keep the same filters and sort. Pattern: ^last_index=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){0,5}$/^[a-z_]+=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){1,5}$. |
| `cycle` | number | No | Two-year election cycle, named by its even year: 2024 covers 2023-2024. |
| `max_amount` | number | No | Maximum amount in dollars. |
| `max_date` | string | No | Latest expenditure date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `min_amount` | number | No | Minimum amount in dollars. |
| `min_date` | string | No | Earliest expenditure date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `most_recent` | boolean | No | Only the latest version of each expenditure (excludes superseded amendments). |
| `payee_name` | string | No | Payee (vendor) name search. Pattern: \S. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `sort` | string | No | Sort. |
| `support_oppose` | string | No | S support, O oppose. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_cursor": null,
  "observed_at_ms": 1797128241543,
  "per_page": 10,
  "records": [],
  "source_url": "https://api.open.fec.gov/v1/schedules/schedule_e/?committee_id=C00500843&sort=-expenditure_date&per_page=10",
  "total_count": 0
}
```

### Notes

- Data comes from FEC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/independent-expenditures.json`](../../../catalog/models/fec/independent-expenditures.json) · Store page: https://www.sandbase.ai/model/fec/independent-expenditures
