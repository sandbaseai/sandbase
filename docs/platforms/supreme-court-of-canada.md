# Supreme Court of Canada API: 4 endpoints with pricing and code examples

Call 4 Supreme Court of Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`decisions-scc-csc-ca/get-decision`](../models/decisions-scc-csc-ca/get-decision.md) | Read what the Court held and why, quote a paragraph, or get a judgment's citations, docket and panel. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-scc-csc-ca%2Fget-decision#inspect) |
| [`decisions-scc-csc-ca/list-decisions`](../models/decisions-scc-csc-ca/list-decisions.md) | Browse what the Court decided in a year, or poll the current year for new judgments. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-scc-csc-ca%2Flist-decisions#inspect) |
| [`decisions-scc-csc-ca/resolve-citation`](../models/decisions-scc-csc-ca/resolve-citation.md) | Turn a citation found in a brief, article or another judgment into the decision record, then read it with get_decision. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-scc-csc-ca%2Fresolve-citation#inspect) |
| [`decisions-scc-csc-ca/search-decisions`](../models/decisions-scc-csc-ca/search-decisions.md) | Find Supreme Court of Canada cases on a legal topic ('duty of care police investigation', 'Charter section 8 search') or by party name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decisions-scc-csc-ca%2Fsearch-decisions#inspect) |

## Quick start

[Preview `decisions-scc-csc-ca/get-decision` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=decisions-scc-csc-ca%2Fget-decision) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "decisions-scc-csc-ca/get-decision", "item_id": 2382}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
