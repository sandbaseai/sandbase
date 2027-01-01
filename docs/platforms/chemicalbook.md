# ChemicalBook API: 3 endpoints with pricing and code examples

Call 3 ChemicalBook endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`chemicalbook/get-cas`](../models/chemicalbook/get-cas.md) | Looking up full chemical identification, structure strings (SMILES/InChI), and physical/safety properties for a known CAS number like… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=chemicalbook%2Fget-cas#inspect) |
| [`chemicalbook/get-product`](../models/chemicalbook/get-product.md) | Reading ChemicalBook's product property sheet for a known CBNumber returned by search_chemicals. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=chemicalbook%2Fget-product#inspect) |
| [`chemicalbook/search-chemicals`](../models/chemicalbook/search-chemicals.md) | Finding a compound's CBNumber, CAS registry number, molecular formula, and formula weight on ChemicalBook. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=chemicalbook%2Fsearch-chemicals#inspect) |

## Quick start

[Preview `chemicalbook/get-cas` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=chemicalbook%2Fget-cas) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "chemicalbook/get-cas", "cas_number": "50-78-2"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
