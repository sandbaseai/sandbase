# FEC Candidates API: pricing, parameters and code examples

`fec/candidates` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find a federal candidate's FEC candidate ID and principal campaign committee before asking for totals, filings or independent expenditures.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves records of candidates running for federal office—House, Senate, and President—registered with the Federal Election Commission (FEC). It accepts filters such as candidate name, FEC candidate ID, political party, office, election year, and state. Each result includes candidate identification, active election cycles, incumbency status, and linked principal campaign committees.

### Use cases

- Look up a politician's FEC candidate ID by name to query their campaign finance filings.
- Identify the principal campaign committee IDs associated with a candidate running in a specific cycle.
- List all registered federal candidates for a specific state, office, or congressional district.
- Filter for active candidates who have reported receipts in the current election cycle.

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

### Response fields

| Field | Meaning |
|---|---|
| `records[].candidate_id` | Nine-character FEC candidate identifier starting with H for House, S for Senate, or P for President. |
| `records[].name` | Full name of the candidate as recorded in their FEC registration. |
| `records[].office_full` | Federal office sought by the candidate, such as President, Senate, or House. |
| `records[].party` | Three-letter FEC political party code, such as DEM, REP, or IND. |
| `records[].cycles` | Array of two-year election cycles during which the candidate was active, denoted by the even year. |
| `records[].incumbent_challenge_full` | Candidate's incumbency status relative to the office sought, such as Incumbent, Challenger, or Open seat. |
| `records[].principal_committees[].committee_id` | Nine-character FEC ID of the candidate's principal campaign committee, starting with C. |
| `records[].has_raised_funds` | Boolean flag indicating whether the candidate's committees have reported any financial receipts. |
| `next_page` | 1-based integer index for the next page of results, or null when on the last page. |
| `total_count` | Total number of candidate records matching the query parameters. |

### Notes

- Use candidate_id or principal_committees[].committee_id to query financial data in [fec/filings](/apis/fec/filings) or [fec/committee-totals](/apis/fec/committee-totals).
- Pagination is controlled using the page parameter alongside next_page, with per_page capped between 1 and 100.
- Party codes must follow the three-letter uppercase FEC format (e.g., DEM, REP, LIB), and state codes must use two-letter postal abbreviations.
- Data comes from FEC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/candidates.json`](../../../catalog/models/fec/candidates.json) · Store page: https://www.sandbase.ai/model/fec/candidates
