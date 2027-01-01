# Federal Court of Appeal API: 4 endpoints with pricing and code examples

Call 4 Federal Court of Appeal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`decisions-fca-caf-gc-ca/get-decision`](../models/decisions-fca-caf-gc-ca/get-decision.md) | Read a decision found with search_decisions, list_decisions or resolve_citation, or from a pasted decisions.fca-caf.gc.ca URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fca-caf-gc-ca%2Fget-decision#inspect) |
| [`decisions-fca-caf-gc-ca/list-decisions`](../models/decisions-fca-caf-gc-ca/list-decisions.md) | Browse what the Court decided in a year, or poll the current year for new decisions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fca-caf-gc-ca%2Flist-decisions#inspect) |
| [`decisions-fca-caf-gc-ca/resolve-citation`](../models/decisions-fca-caf-gc-ca/resolve-citation.md) | Turn a citation or docket number found in another document into the decision's item id, then read it with get_decision. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fca-caf-gc-ca%2Fresolve-citation#inspect) |
| [`decisions-fca-caf-gc-ca/search-decisions`](../models/decisions-fca-caf-gc-ca/search-decisions.md) | Find Federal Court of Appeal cases on a legal topic ('procedural fairness', 'Income Tax Act section 231.2') or by party name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-fca-caf-gc-ca%2Fsearch-decisions#inspect) |

## Quick start

[Preview `decisions-fca-caf-gc-ca/get-decision` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=decisions-fca-caf-gc-ca%2Fget-decision) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "decisions-fca-caf-gc-ca/get-decision", "item_id": 521747}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
