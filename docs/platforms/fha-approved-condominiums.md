# FHA Approved Condominiums API: 3 endpoints with pricing and code examples

Call 3 FHA Approved Condominiums endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`entp-hud/get-condo-comments`](../models/entp-hud/get-condo-comments.md) | A search_condos row has has_comments true (or you want to check), and you need the comment text for a condo_id / submission. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=entp-hud%2Fget-condo-comments#inspect) |
| [`entp-hud/get-condo-project`](../models/entp-hud/get-condo-project.md) | You have a condo_id (and optionally a submission) from search_condos or a pasted f17condo-maint.cfm URL and need the project's record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=entp-hud%2Fget-condo-project#inspect) |
| [`entp-hud/search-condos`](../models/entp-hud/search-condos.md) | You need to find FHA-approved (or expired/rejected/withdrawn) condominium projects by location, name or id, or to enumerate a state's or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=entp-hud%2Fsearch-condos#inspect) |

## Quick start

[Preview `entp-hud/get-condo-comments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=entp-hud%2Fget-condo-comments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "entp-hud/get-condo-comments", "condo_id": "A014977"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
