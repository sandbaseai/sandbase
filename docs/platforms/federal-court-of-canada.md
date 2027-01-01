# Federal Court of Canada API: 4 endpoints with pricing and code examples

Call 4 Federal Court of Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`decisions-fct-cf-gc-ca/get-decision`](../models/decisions-fct-cf-gc-ca/get-decision.md) | Read what the Court held and why, quote a paragraph, or get a decision's citation, file numbers and judge. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fct-cf-gc-ca%2Fget-decision#inspect) |
| [`decisions-fct-cf-gc-ca/list-decisions`](../models/decisions-fct-cf-gc-ca/list-decisions.md) | See what the Federal Court decided in a given year or browse the latest decisions (pass the current year). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fct-cf-gc-ca%2Flist-decisions#inspect) |
| [`decisions-fct-cf-gc-ca/resolve-citation`](../models/decisions-fct-cf-gc-ca/resolve-citation.md) | Turn a citation or docket number from a brief, an article or another judgment into an item id, then read the decision with get_decision. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fct-cf-gc-ca%2Fresolve-citation#inspect) |
| [`decisions-fct-cf-gc-ca/search-decisions`](../models/decisions-fct-cf-gc-ca/search-decisions.md) | Find Federal Court cases on a legal topic ('procedural fairness', 'humanitarian and compassionate', 'patent infringement') or by party name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fct-cf-gc-ca%2Fsearch-decisions#inspect) |

## Quick start

[Preview `decisions-fct-cf-gc-ca/get-decision` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=decisions-fct-cf-gc-ca%2Fget-decision) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "decisions-fct-cf-gc-ca/get-decision", "item_id": 531684}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
