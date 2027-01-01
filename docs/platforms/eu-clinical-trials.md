# EU Clinical Trials API: 2 endpoints with pricing and code examples

Call 2 EU Clinical Trials endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`euclinicaltrials-eu/search`](../models/euclinicaltrials-eu/search.md) | Find EU trials on a condition or medicine, from a sponsor, in an EU/EEA country, with a status or decided in a period, before calling… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=euclinicaltrials-eu%2Fsearch#inspect) |
| [`euclinicaltrials-eu/study`](../models/euclinicaltrials-eu/study.md) | You have an EU CT number (from search or a pasted euclinicaltrials.eu link) or a trial's NCT, EudraCT, ISRCTN or WHO UTN number and need… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=euclinicaltrials-eu%2Fstudy#inspect) |

## Quick start

[Preview `euclinicaltrials-eu/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=euclinicaltrials-eu%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "euclinicaltrials-eu/search"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
