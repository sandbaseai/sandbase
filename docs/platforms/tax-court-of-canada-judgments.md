# Tax Court of Canada Judgments API: 4 endpoints with pricing and code examples

Call 4 Tax Court of Canada Judgments endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`decision-tcc-cci-gc-ca/get-decision`](../models/decision-tcc-cci-gc-ca/get-decision.md) | Read what the Court held and why, quote a paragraph, or get a judgment's file numbers, judge and procedure. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decision-tcc-cci-gc-ca%2Fget-decision#inspect) |
| [`decision-tcc-cci-gc-ca/list-decisions`](../models/decision-tcc-cci-gc-ca/list-decisions.md) | Browse what the Tax Court of Canada decided in a given year, or watch for new judgments (the current year lists the latest first). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decision-tcc-cci-gc-ca%2Flist-decisions#inspect) |
| [`decision-tcc-cci-gc-ca/resolve-citation`](../models/decision-tcc-cci-gc-ca/resolve-citation.md) | Turn a citation or docket number found in a notice of appeal, article or another judgment into the decision record, then read it with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decision-tcc-cci-gc-ca%2Fresolve-citation#inspect) |
| [`decision-tcc-cci-gc-ca/search-decisions`](../models/decision-tcc-cci-gc-ca/search-decisions.md) | Find Tax Court of Canada cases on a tax topic ('input tax credits', 'gross negligence penalty', 'insurable employment') or by party name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=decision-tcc-cci-gc-ca%2Fsearch-decisions#inspect) |

## Quick start

[Preview `decision-tcc-cci-gc-ca/get-decision` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=decision-tcc-cci-gc-ca%2Fget-decision) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "decision-tcc-cci-gc-ca/get-decision", "item_id": 521715}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
