# Graded Cards API: 3 endpoints with pricing and code examples

Call 3 Graded Cards endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`graded-cards/graded-cert`](../models/graded-cards/graded-cert.md) | Look up trading card details, grades, population counts, valuation estimates, and recent sales by certificate number and grading company. | [variable (reference: $0.00338)](https://sandbaseai.github.io/cli/?model=graded-cards%2Fgraded-cert#inspect) |
| [`graded-cards/population`](../models/graded-cards/population.md) | Get graded card population counts, gem rates, and grade distributions across grading companies using a card ID. | [variable (reference: $0.00338)](https://sandbaseai.github.io/cli/?model=graded-cards%2Fpopulation#inspect) |
| [`graded-cards/population-search`](../models/graded-cards/population-search.md) | Search graded trading cards across major grading services using descriptive text to find card identifiers, overall populations, and gem… | [variable (reference: $0.00225)](https://sandbaseai.github.io/cli/?model=graded-cards%2Fpopulation-search#inspect) |

## Quick start

[Preview `graded-cards/graded-cert` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=graded-cards%2Fgraded-cert) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "graded-cards/graded-cert", "certNumber": "0011562845", "gradingCompany": "BGS"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
