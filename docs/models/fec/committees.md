# FEC Committees API: pricing, parameters and code examples

`fec/committees` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a campaign, PAC or party committee to its FEC committee ID, or list the committees linked to a candidate.

## Pricing

- **$0.01 per call** (USD)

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

Search FEC-registered committees: candidate campaign committees, PACs, super PACs, hybrid PACs and party committees. Filter by name, committee ID, linked candidate, committee type, designation, state, party or cycle. Rows carry type, designation, treasurer, linked candidate IDs and active cycles.

### When to use

Resolve a campaign, PAC or party committee to its FEC committee ID, or list the committees linked to a candidate.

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

### Notes

- Data comes from FEC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/committees.json`](../../../catalog/models/fec/committees.json) · Store page: https://www.sandbase.ai/model/fec/committees
