# FEC Candidates API: pricing, parameters and code examples

`fec/candidates` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find a federal candidate's FEC candidate ID and principal campaign committee before asking for totals, filings or independent expenditures.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/candidates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/candidates', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/candidates", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/candidates", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fec/candidates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; pass the previous next_page with the same filters.  |
| `cycle` | number |  | Cycle in which the candidate was active, named by its even year: 2024 covers 2023-2024.  |
| `party` | string |  | Three-letter FEC party code, e.g. DEM, REP, LIB, GRE, IND. Pattern: ^[A-Za-z0-9]{3}$.  |
| `query` | string |  | Name search, e.g. warren. Pattern: \S.  |
| `state` | string |  | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$.  |
| `office` | string |  | H House, S Senate, P President.  |
| `district` | string |  | House district, two digits (00 at-large). Pattern: ^[0-9]{2}$.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `candidate_id` | string |  | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$.  |
| `election_year` | number |  | Year of an election the candidate ran in.  |
| `has_raised_funds` | boolean |  | Only candidates whose committees reported receipts.  |
| `is_active_candidate` | boolean |  | Is active candidate.  |

## Details

Search FEC candidates for federal office (House, Senate, President) by name, ID, office, state, party, district or election year. Each row is one FEC candidate ID with party, incumbency, status, the cycles it is active in and its principal campaign committees.

### When to use

Find a federal candidate's FEC candidate ID and principal campaign committee before asking for totals, filings or independent expenditures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/candidates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `candidate_id` | string | No | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$. |
| `cycle` | number | No | Cycle in which the candidate was active, named by its even year: 2024 covers 2023-2024. |
| `district` | string | No | House district, two digits (00 at-large). Pattern: ^[0-9]{2}$. |
| `election_year` | number | No | Year of an election the candidate ran in. |
| `has_raised_funds` | boolean | No | Only candidates whose committees reported receipts. |
| `is_active_candidate` | boolean | No | Is active candidate. |
| `office` | string | No | H House, S Senate, P President. |
| `page` | number | No | 1-based page; pass the previous next_page with the same filters. |
| `party` | string | No | Three-letter FEC party code, e.g. DEM, REP, LIB, GRE, IND. Pattern: ^[A-Za-z0-9]{3}$. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `query` | string | No | Name search, e.g. warren. Pattern: \S. |
| `state` | string | No | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_page": 2,
  "observed_at_ms": 1797128239347,
  "page": 1,
  "per_page": 10,
  "records": [
    {
      "active_through": 2024,
      "candidate_id": "P40014052",
      "candidate_inactive": false,
      "candidate_status": "N",
      "cycles": [
        2024
      ],
      "district": "00",
      "district_number": 0,
      "election_districts": [
        "00"
      ],
      "election_years": [
        2024
      ],
      "fec_url": "https://www.fec.gov/data/candidate/P40014052/",
      "federal_funds_flag": false,
      "first_file_date": "2023-06-24",
      "has_raised_funds": false,
      "inactive_election_years": null,
      "incumbent_challenge": "C",
      "incumbent_challenge_full": "Challenger",
      "last_f2_date": "2023-06-24",
      "last_file_date": "2023-06-24",
      "load_date": "2023-07-10T21:05:09",
      "name": "212 N HALF  W. JOHN, RODNEY HOWARD MR.",
      "office": "P",
      "office_full": "President",
      "party": "IND",
      "party_full": "INDEPENDENT",
      "principal_committees": [
        {
          "affiliated_committee_name": "NONE",
          "candidate_ids": [
            "P40014052"
          ],
          "committee_id": "C00843664",
          "committee_type": "P",
          "committee_type_full": "Presidential",
          "cycles": [
            2024
          ],
          "designated_agent_city": "CHAMPAIGN",
          "designated_agent_first_name": "RODNEY",
          "designated_agent_last_name": "HOWARD",
          "designated_agent_middle_name": "JAMES",
          "designated_agent_name": "HOWARD, RODNEY JAMES MR.",
          "designated_agent_phone_number": null,
          "designated_agent_prefix": "MR.",
          "designated_agent_state": "IL",
          "designated_agent_street1": "212 N HALF W. JOHN",
          "designated_agent_street2": null,
          "designated_agent_suffix": null,
          "designated_agent_title": null,
          "designated_agent_zip": "61820",
          "designation": "P",
          "designation_full": "Principal campaign committee",
          "filing_frequency": "Q",
          "first_f1_date": "2023-06-24",
          "first_file_date": "2023-06-24",
          "last_f1_date": "2023-06-24",
          "last_file_date": "2023-06-24",
          "name": "RODNEY JAMES HOWARD",
          "organization_type": null,
          "organization_type_full": null,
          "party": "IND",
          "party_full": "INDEPENDENT",
          "state": "IL",
          "treasurer_name": "HOWARD, RODNEY JAMES MR."
        }
      ],
      "state": "US"
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/candidates/search/?sort=name&page=1&per_page=10",
  "total_count": 54934,
  "total_pages": 5494
}
```

### Notes

- Data comes from FEC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/candidates.json`](../../../catalog/models/fec/candidates.json) · Store page: https://www.sandbase.ai/model/fec/candidates
