# FEC Committees API: pricing, parameters and code examples

`fec/committees` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a campaign, PAC or party committee to its FEC committee ID, or list the committees linked to a candidate.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/committees"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/committees', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/committees", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/committees", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fec/committees` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; pass the previous next_page with the same filters.  |
| `cycle` | number |  | Cycle in which the committee was active, named by its even year: 2024 covers 2023-2024.  |
| `party` | string |  | Three-letter FEC party code, e.g. DEM, REP, LIB, GRE, IND. Pattern: ^[A-Za-z0-9]{3}$.  |
| `query` | string |  | Name search, e.g. actblue. Pattern: \S.  |
| `state` | string |  | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `designation` | string |  | A authorized by a candidate, P principal campaign committee, J joint fundraiser, U unauthorized, B lobbyist/registrant PAC, D leadership PAC.  |
| `candidate_id` | string |  | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$.  |
| `committee_id` | string |  | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$.  |
| `committee_type` | string |  | P presidential, H House, S Senate, N PAC (nonqualified), Q PAC (qualified), O super PAC, V/W hybrid PAC, X/Y party, Z national party nonfederal, I independent expenditor, C communication cost, D delegate, E…  |

## Details

Returns FEC-registered committees including principal campaign committees, PACs, super PACs, and party committees. Queries accept optional filters such as committee ID, candidate ID, committee type, designation, party, state, cycle, or a text search string. Each record provides registration metadata, filing frequency, active election cycles, and associated candidate IDs.

### Use cases

- Look up the official FEC committee ID and principal status for a candidate's campaign committee.
- List all political action committees and joint fundraising committees registered in a specific state.
- Find all committees authorized by or affiliated with a particular federal candidate ID.
- Filter for active super PACs and hybrid PACs operating during a given two-year election cycle.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/committees" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `candidate_id` | string | No | FEC candidate ID, e.g. S2MA00170 (H House, S Senate, P President). Pattern: ^[HSPhsp][0-9A-Za-z]{8}$. |
| `committee_id` | string | No | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$. |
| `committee_type` | string | No | P presidential, H House, S Senate, N PAC (nonqualified), Q PAC (qualified), O super PAC, V/W hybrid PAC, X/Y party, Z national party nonfederal, I independent expenditor, C communication cost, D delegate, E electioneering, U single-candidate IE. |
| `cycle` | number | No | Cycle in which the committee was active, named by its even year: 2024 covers 2023-2024. |
| `designation` | string | No | A authorized by a candidate, P principal campaign committee, J joint fundraiser, U unauthorized, B lobbyist/registrant PAC, D leadership PAC. |
| `page` | number | No | 1-based page; pass the previous next_page with the same filters. |
| `party` | string | No | Three-letter FEC party code, e.g. DEM, REP, LIB, GRE, IND. Pattern: ^[A-Za-z0-9]{3}$. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `query` | string | No | Name search, e.g. actblue. Pattern: \S. |
| `state` | string | No | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_page": null,
  "observed_at_ms": 1797128239723,
  "page": 1,
  "per_page": 10,
  "records": [
    {
      "affiliated_committee_name": "MASSACHUSETTS SENATE VICTORY 2024",
      "candidate_ids": [
        "S2MA00170"
      ],
      "committee_id": "C00500843",
      "committee_type": "S",
      "committee_type_full": "Senate",
      "cycles": [
        2012
      ],
      "designated_agent_city": null,
      "designated_agent_first_name": null,
      "designated_agent_last_name": null,
      "designated_agent_middle_name": null,
      "designated_agent_name": null,
      "designated_agent_phone_number": null,
      "designated_agent_prefix": null,
      "designated_agent_state": null,
      "designated_agent_street1": null,
      "designated_agent_street2": null,
      "designated_agent_suffix": null,
      "designated_agent_title": null,
      "designated_agent_zip": null,
      "designation": "P",
      "designation_full": "Principal campaign committee",
      "fec_url": "https://www.fec.gov/data/committee/C00500843/",
      "filing_frequency": "Q",
      "first_f1_date": "2011-08-18",
      "first_file_date": "2011-08-18",
      "last_f1_date": "2025-08-26",
      "last_file_date": "2026-11-19",
      "name": "WARREN FOR SENATE, INC.",
      "organization_type": null,
      "organization_type_full": null,
      "party": "DEM",
      "party_full": "DEMOCRATIC PARTY",
      "sponsor_candidate_ids": null,
      "sponsor_candidate_list": [],
      "state": "MA",
      "treasurer_name": "EGERMAN, PAUL"
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/committees/?committee_id=C00500843&sort=name&page=1&per_page=10",
  "total_count": 1,
  "total_pages": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].committee_id` | The unique nine-character FEC identification number assigned to the committee. |
| `records[].name` | The registered legal name of the committee. |
| `records[].committee_type` | Single-letter code representing the committee structure, such as 'S' for Senate, 'H' for House, or 'O' for super PAC. |
| `records[].designation` | Single-letter code denoting the committee's role, such as 'P' for principal campaign committee or 'J' for joint fundraiser. |
| `records[].candidate_ids[]` | FEC candidate IDs directly associated with or supported by this committee. |
| `records[].cycles[]` | Two-year election cycles, designated by the even ending year, during which the committee was active. |
| `records[].party` | Three-letter political party abbreviation, such as 'DEM' or 'REP'. |
| `records[].first_file_date` | The date of the committee's initial filing with the FEC, formatted as YYYY-MM-DD. |
| `records[].treasurer_name` | Full name of the designated treasurer of record for the committee. |
| `total_count` | The total number of committee records matching the search criteria across all pages. |

### Notes

- Pagination is 1-based using `page` and `per_page` (maximum 100); subsequent pages can be fetched using the value returned in `next_page`.
- Election cycles are identified by their even-numbered ending year (e.g., 2024 covers the 2023–2024 cycle).
- Candidate IDs passed in `candidate_id` must match standard FEC formats, such as those returned by the [fec/candidates](/apis/fec/candidates) API.
- To view aggregate financial receipts and spending for a retrieved committee, query [fec/committee-totals](/apis/fec/committee-totals) using the `committee_id`.
- Data comes from FEC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/committees.json`](../../../catalog/models/fec/committees.json) · Store page: https://www.sandbase.ai/model/fec/committees
