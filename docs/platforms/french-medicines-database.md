# French Medicines Database API: 3 endpoints with pricing and code examples

Call 3 French Medicines Database endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`base-donnees-publique-medicaments-gouv-fr/assessments`](../models/base-donnees-publique-medicaments-gouv-fr/assessments.md) | For HAS ratings across medicines: "which drugs got ASMR I to III in 2026", "which medicines were rated SMR insuffisant last year", "every… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=base-donnees-publique-medicaments-gouv-fr%2Fassessments#inspect) |
| [`base-donnees-publique-medicaments-gouv-fr/get`](../models/base-donnees-publique-medicaments-gouv-fr/get.md) | After `search`, or with a CIS (`62689214`), a CIP13 from a pack or a base-donnees-publique.medicaments.gouv.fr link: is a medicine… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=base-donnees-publique-medicaments-gouv-fr%2Fget#inspect) |
| [`base-donnees-publique-medicaments-gouv-fr/search`](../models/base-donnees-publique-medicaments-gouv-fr/search.md) | Start here to find a French medicine's CIS code ("Ozempic", "pembrolizumab", "which medicines does Novo Nordisk hold in France", "what was… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=base-donnees-publique-medicaments-gouv-fr%2Fsearch#inspect) |

## Quick start

[Preview `base-donnees-publique-medicaments-gouv-fr/assessments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=base-donnees-publique-medicaments-gouv-fr%2Fassessments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "base-donnees-publique-medicaments-gouv-fr/assessments"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
