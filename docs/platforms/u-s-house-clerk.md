# U.S. House Clerk API: 6 endpoints with pricing and code examples

Call 6 U.S. House Clerk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`house-clerk/member`](../models/house-clerk/member.md) | You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile. | about $0.01 per call |
| [`house-clerk/member-vote`](../models/house-clerk/member-vote.md) | Answering 'how did member X vote on roll call N of session S of the Cth Congress'. | about $0.01 per call |
| [`house-clerk/member-votes`](../models/house-clerk/member-votes.md) | Listing how a current member has been voting recently. | about $0.01 per call |
| [`house-clerk/members`](../models/house-clerk/members.md) | Finding a member's Bioguide ID by state or party, or enumerating a delegation. | about $0.01 per call |
| [`house-clerk/vote`](../models/house-clerk/vote.md) | You know the congress, session and roll call number (for example from `votes` or from a clerk.house.gov/Votes/{year}{roll} URL) and want… | about $0.01 per call |
| [`house-clerk/votes`](../models/house-clerk/votes.md) | Finding roll call numbers (to pass to `vote` or `member_vote`) for a bill, a date range or a session; browsing what the House voted on. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member", "bioguide_id": "O000172"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
