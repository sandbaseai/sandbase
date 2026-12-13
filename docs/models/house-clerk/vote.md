# House Clerk Vote API: pricing, parameters and code examples

`house-clerk/vote` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You know the congress, session and roll call number (for example from `votes` or from a clerk.house.gov/Votes/{year}{roll} URL) and want the full result with member positions.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/vote"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/vote', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/vote", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/vote", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/house-clerk/vote` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternative to congress/session/roll: a clerk.house.gov vote URL such as https://clerk.house.gov/Votes/2025145 or https://clerk.house.gov/evs/2025/roll145.xml ({year}{roll} or {year}/roll{roll}).  |
| `roll` | number |  | Roll call number within the session. Required unless `url` is given.  |
| `party` | string |  | Keep only members of this party as coded by the Clerk (D, R, I).  |
| `state` | string |  | Keep only members from this two-letter state or territory postal code (e.g. NY). Pattern: ^[A-Za-z]{2}$.  |
| `congress` | number |  | Congress number (101 = 1989-1990, 119 = 2025-2026). Required unless `url` is given.  |
| `position` | string |  | Keep only members who voted this way. Yea-and-nay votes use Yea/Nay; recorded votes use Aye/No; the value is matched exactly as the Clerk records it.  |
| `session_param` | number |  | Session of the congress: 1 (odd year) or 2 (even year). Required unless `url` is given.  |

## Details

One House roll call vote by congress, session and roll call number: question, legislation, type, result, date and time, totals by party and overall, and each member's recorded position keyed by Bioguide ID (optionally filtered by state, party or position). Read from the Clerk's roll call XML at /evs/{year}/roll{nnn}.xml; the year is derived from congress and session and cross-checked against the document.

### When to use

You know the congress, session and roll call number (for example from `votes` or from a clerk.house.gov/Votes/{year}{roll} URL) and want the full result with member positions. Use `member_vote` for a single member.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/vote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `congress` | number | No | Congress number (101 = 1989-1990, 119 = 2025-2026). Required unless `url` is given. |
| `party` | string | No | Keep only members of this party as coded by the Clerk (D, R, I). |
| `position` | string | No | Keep only members who voted this way. Yea-and-nay votes use Yea/Nay; recorded votes use Aye/No; the value is matched exactly as the Clerk records it. |
| `roll` | number | No | Roll call number within the session. Required unless `url` is given. |
| `session_param` | number | No | Session of the congress: 1 (odd year) or 2 (even year). Required unless `url` is given. |
| `state` | string | No | Keep only members from this two-letter state or territory postal code (e.g. NY). Pattern: ^[A-Za-z]{2}$. |
| `url` | string | No | Alternative to congress/session/roll: a clerk.house.gov vote URL such as https://clerk.house.gov/Votes/2025145 or https://clerk.house.gov/evs/2025/roll145.xml ({year}{roll} or {year}/roll{roll}). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "79234b098113196049600df32a060e00977e244613323368e2658947e834e0ce",
      "capability": "legislative-votes/vote",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: `congress`, `session` and `roll` are required unless `url` is given",
        "status": 400
      },
      "feedbackRef": "aznlwa3ey4m",
      "feedbackToken": "v1.WyI3OTIzNGIwOTgxMTMxOTYwNDk2MDBkZjMyYTA2MGUwMDk3N2UyNDQ2MTMzMjMzNjhlMjY1ODk0N2U4MzRlMGNlIiwiY2xlcmstaG91c2UtZ292IiwibGVnaXNsYXRpdmUtdm90ZXMvdm90ZSIsMTc5Nz...",
      "provider": "clerk-house-gov",
      "providerRequestId": "4446dac1-05c4-4656-91fe-e5c50d07d467",
      "workflowRunId": "4446dac1-05c4-4656-91fe-e5c50d07d467"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from House Clerk through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/vote.json`](../../../catalog/models/house-clerk/vote.json) · Store page: https://www.sandbase.ai/model/house-clerk/vote
