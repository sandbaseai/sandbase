# House Clerk Members API: pricing, parameters and code examples

`house-clerk/members` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Finding a member's Bioguide ID by state or party, or enumerating a delegation.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/members"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/members', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/members", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/members", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/house-clerk/members` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `party` | string |  | Party.  |
| `state` | string |  | Two-letter state or territory postal code (NY, PR, DC). Pattern: ^[A-Za-z]{2}$.  |

## Details

Current members of the U.S. House of Representatives (including delegates and the resident commissioner) from the Clerk's MemberData.xml roster, optionally filtered by state and party: Bioguide ID, names, party, state, district, hometown, office, phone, elected and sworn dates, committee and subcommittee assignments with rank. Also lists vacant seats.

### When to use

Finding a member's Bioguide ID by state or party, or enumerating a delegation. Use `member` for one known Bioguide ID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/members" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `party` | string | No | Party. |
| `state` | string | No | Two-letter state or territory postal code (NY, PR, DC). Pattern: ^[A-Za-z]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "congress": 119,
  "count": 438,
  "filters": {
    "party": null,
    "state": null
  },
  "members": [
    {
      "bioguide_id": "B001323",
      "caucus": "R",
      "committees": [
        {
          "code": "II00",
          "kind": "committee",
          "leadership": null,
          "name": "Committee on Natural Resources",
          "rank": 22
        }
      ],
      "district": "At Large",
      "district_number": 0,
      "elected_date": "2024-11-05",
      "first_name": "Nicholas",
      "formal_name": "Mr. Begich",
      "hometown": "Chugiak",
      "last_name": "Begich",
      "member_url": "https://clerk.house.gov/Members/B001323",
      "middle_name": "J.",
      "name": "Nicholas J. Begich III",
      "office": "153 CHOB",
      "party": "R",
      "phone": "(202) 225-5765",
      "prior_congress": 0,
      "sort_name": "BEGICH,NICHOLAS",
      "state": "AK",
      "state_district": "AK00",
      "state_name": "Alaska",
      "suffix": "III",
      "sworn_date": "2025-01-03"
    }
  ],
  "observed_at_ms": 1797167765402,
  "publish_date": "December 3, 2026",
  "session": 2,
  "source_url": "https://clerk.house.gov/xml/lists/MemberData.xml",
  "vacancies": [
    {
      "district": "34th",
      "note": "Vacancy due to the resignation of Jimmy Gomez, December 3, 2026.",
      "state": "CA"
    }
  ]
}
```

### Notes

- Data comes from House Clerk through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/members.json`](../../../catalog/models/house-clerk/members.json) · Store page: https://www.sandbase.ai/model/house-clerk/members
