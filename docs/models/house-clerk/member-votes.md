# House Clerk Member Votes API: pricing, parameters and code examples

`house-clerk/member-votes` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Listing how a current member has been voting recently.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member-votes", "bioguide_id": "O000172"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member-votes', {'bioguide_id': 'O000172'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/member-votes", {
  "bioguide_id": "O000172"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/member-votes", sandbase.Params{
	"bioguide_id": "O000172",
})
```

Same call via the path form: `POST /v1/api/house-clerk/member-votes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page of 10 rows, 1 by default. The continuation cursor is the next page number.  |
| `bioguide_id` | string | yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL.  |

## Details

This API retrieves recent roll call voting records for a sitting member of the U.S. House of Representatives during the current Congress. Requests require a member's Bioguide ID or Clerk profile URL, along with an optional page number. Results are returned in reverse chronological order with up to 10 votes per page.

### Use cases

- Displaying a representative's latest floor votes on a public accountability dashboard.
- Tracking how a specific lawmaker voted on recently passed bills during the current session.
- Generating alerts for advocacy groups when a monitored member casts a vote.
- Auditing recent voting activity and attendance for sitting House members.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member-votes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL. |
| `page` | number | No | Page of 10 rows, 1 by default. The continuation cursor is the next page number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "74737b5d78f0ab1fae21ca7aff3be1038af894cd5a2135c4e227b928e8b394d8",
      "capability": "legislative-votes/member_votes",
      "error": {
        "code": "provider_error",
        "message": "The data source changed what it returns, and this provider can no longer read it. Retrying will not help until the provider is updated. Nothing was charged.",
        "status": 502
      },
      "feedbackRef": "aPLFmTEpCe9",
      "feedbackToken": "v1.WyI3NDczN2I1ZDc4ZjBhYjFmYWUyMWNhN2FmZjNiZTEwMzhhZjg5NGNkNWEyMTM1YzRlMjI3YjkyOGU4YjM5NGQ4IiwiY2xlcmstaG91c2UtZ292IiwibGVnaXNsYXRpdmUtdm90ZXMvbWVtYmVyX3ZvdG...",
      "provider": "clerk-house-gov",
      "providerRequestId": "d8bca878-2ed0-4e64-a050-0d70be11735d",
      "workflowRunId": "d8bca878-2ed0-4e64-a050-0d70be11735d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution metadata, output data, or service error responses. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the execution record. |
| `alexandria[].capability` | The name of the internal capability executed, such as legislative-votes/member_votes. |
| `alexandria[].error.code` | Machine-readable string categorizing the failure type, such as provider_error. |
| `alexandria[].error.message` | Human-readable description detailing why the request failed. |
| `alexandria[].error.status` | HTTP status code representing the upstream service failure, such as 502. |
| `alexandria[].provider` | Identifier of the upstream data source provider, such as clerk-house-gov. |

### Notes

- The bioguide_id parameter accepts either an alphanumeric Bioguide ID (like O000172) or a full Clerk member URL.
- Results paginate in batches of 10 rows; set page to the next integer to fetch subsequent records.
- This endpoint only lists votes from the current Congress; for older records on a specific roll call, use [house-clerk/member-vote](/apis/house-clerk/member-vote).
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/member-votes.json`](../../../catalog/models/house-clerk/member-votes.json) · Store page: https://www.sandbase.ai/model/house-clerk/member-votes
