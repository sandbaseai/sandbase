# House Clerk Member Vote API: pricing, parameters and code examples

`house-clerk/member-vote` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Answering 'how did member X vote on roll call N of session S of the Cth Congress'.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member-vote", "bioguide_id": "O000172", "congress": 101, "roll": 10, "session_param": 2}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member-vote', {'bioguide_id': 'O000172', 'congress': 101, 'roll': 10, 'session_param': 2})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/member-vote", {
  "bioguide_id": "O000172",
  "congress": 101,
  "roll": 10,
  "session_param": 2
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/member-vote", sandbase.Params{
	"bioguide_id": "O000172",
	"congress": 101,
	"roll": 10,
	"session_param": 2,
})
```

Same call via the path form: `POST /v1/api/house-clerk/member-vote` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `roll` | number | yes | Roll.  |
| `congress` | number | yes | Congress.  |
| `bioguide_id` | string | yes | Biographical Directory of Congress ID, e.g. O000172 (case-insensitive). Pattern: ^[A-Za-z][0-9]{6}$.  |
| `session_param` | number | yes | Session.  |

## Details

The House Clerk Member Vote API returns a specific U.S. House representative's vote position on an individual roll call, alongside vote metadata such as the question, legislation, and vote totals. Requests require the member's Bioguide ID, Congress number, session number, and roll call number.

### Use cases

- Checking how a specific representative voted on a landmark roll call vote.
- Verifying a member's voting record against published roll call results for constituent scorecards.
- Auditing attendance by confirming whether a representative was present, absent, or abstaining on a vote.
- Displaying individual voting decisions alongside overall tally results in legislative tracking apps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member-vote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172", "congress": 101, "roll": 10, "session_param": 2}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Biographical Directory of Congress ID, e.g. O000172 (case-insensitive). Pattern: ^[A-Za-z][0-9]{6}$. |
| `congress` | number | Yes | Congress. |
| `roll` | number | Yes | Roll. |
| `session_param` | number | Yes | Session. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "c79753e1c594a42ebe48f705894dde2d27e32c2911435ec84e03db68e09a0082",
      "capability": "legislative-votes/member_vote",
      "error": {
        "code": "provider_error",
        "message": "The data source changed what it returns, and this provider can no longer read it. Retrying will not help until the provider is updated. Nothing was charged.",
        "status": 502
      },
      "feedbackRef": "agk57uaWQNR",
      "feedbackToken": "v1.WyJjNzk3NTNlMWM1OTRhNDJlYmU0OGY3MDU4OTRkZGUyZDI3ZTMyYzI5MTE0MzVlYzg0ZTAzZGI2OGUwOWEwMDgyIiwiY2xlcmstaG91c2UtZ292IiwibGVnaXNsYXRpdmUtdm90ZXMvbWVtYmVyX3ZvdG...",
      "provider": "clerk-house-gov",
      "providerRequestId": "bcb7edd6-3cec-4b9b-863d-bad2f6e3d433",
      "workflowRunId": "bcb7edd6-3cec-4b9b-863d-bad2f6e3d433"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider responses and execution details returned for the query. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the query execution. |
| `alexandria[].capability` | Identifier of the specific provider capability invoked, such as legislative-votes/member_vote. |
| `alexandria[].error.code` | Machine-readable error classification string returned when an execution failure occurs. |
| `alexandria[].error.message` | Plain-text explanation describing the failure cause. |
| `alexandria[].error.status` | HTTP status code associated with the provider error. |
| `alexandria[].provider` | Identifier string representing the upstream data source provider. |

### Notes

- The `bioguide_id` parameter must match the format of an initial letter followed by six digits (for example, O000172).
- `congress`, `session_param`, and `roll` must be supplied as numbers.
- To inspect all member positions for a roll call instead of a single representative, use [house-clerk/vote](/apis/house-clerk/vote).
- To browse multiple votes cast across a session for a member, use [house-clerk/member-votes](/apis/house-clerk/member-votes).
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/member-vote.json`](../../../catalog/models/house-clerk/member-vote.json) · Store page: https://www.sandbase.ai/model/house-clerk/member-vote
