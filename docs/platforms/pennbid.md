# PennBid API: 3 endpoints with pricing and code examples

Call 3 PennBid endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pennbid-bonfirehub/get-opportunity`](../models/pennbid-bonfirehub/get-opportunity.md) | Resolve a PennBid ProjectID or a pasted https://pennbid.bonfirehub.com/opportunities/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pennbid-bonfirehub%2Fget-opportunity#inspect) |
| [`pennbid-bonfirehub/list-open-opportunities`](../models/pennbid-bonfirehub/list-open-opportunities.md) | Find currently open bids/RFPs on PennBid by keyword (project name or awarding agency) or closing window, then pass `project_id` to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pennbid-bonfirehub%2Flist-open-opportunities#inspect) |
| [`pennbid-bonfirehub/list-past-opportunities`](../models/pennbid-bonfirehub/list-past-opportunities.md) | Look up closed PennBid solicitations by keyword, closing window or public-award flag, for example to find awarded projects of an agency;… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pennbid-bonfirehub%2Flist-past-opportunities#inspect) |

## Quick start

[Preview `pennbid-bonfirehub/get-opportunity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pennbid-bonfirehub%2Fget-opportunity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pennbid-bonfirehub/get-opportunity", "project_id": "264333"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
