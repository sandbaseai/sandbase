# U.S. House Clerk API: 5 endpoints with pricing and code examples

Call 5 U.S. House Clerk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`house-clerk/member`](../models/house-clerk/member.md) | You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=house-clerk%2Fmember#inspect) |
| [`house-clerk/member-vote`](../models/house-clerk/member-vote.md) | Answering 'how did member X vote on roll call N of session S of the Cth Congress'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=house-clerk%2Fmember-vote#inspect) |
| [`house-clerk/members`](../models/house-clerk/members.md) | Finding a member's Bioguide ID by state or party, or enumerating a delegation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=house-clerk%2Fmembers#inspect) |
| [`house-clerk/vote`](../models/house-clerk/vote.md) | You know the congress, session and roll call number (for example from `votes` or from a clerk.house.gov/Votes/{year}{roll} URL) and want… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=house-clerk%2Fvote#inspect) |
| [`house-clerk/votes`](../models/house-clerk/votes.md) | Finding roll call numbers (to pass to `vote` or `member_vote`) for a bill, a date range or a session; browsing what the House voted on. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=house-clerk%2Fvotes#inspect) |

## Quick start

[Preview `house-clerk/member` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=house-clerk%2Fmember) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member", "bioguide_id": "O000172"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
