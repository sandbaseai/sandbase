# Fantasy Football Calculator NFL API: 2 endpoints with pricing and code examples

Call 2 Fantasy Football Calculator NFL endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fantasyfootballcalculator/adp`](../models/fantasyfootballcalculator/adp.md) | Where players go in drafts for a scoring format and league size, this season or any season back to 2007. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasyfootballcalculator%2Fadp#inspect) |
| [`fantasyfootballcalculator/rankings`](../models/fantasyfootballcalculator/rankings.md) | This week's start/sit order and projected points for a position in standard, PPR, half-PPR or 2-QB scoring, or long-term dynasty and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasyfootballcalculator%2Frankings#inspect) |

## Quick start

[Preview `fantasyfootballcalculator/adp` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fantasyfootballcalculator%2Fadp) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fantasyfootballcalculator/adp"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
