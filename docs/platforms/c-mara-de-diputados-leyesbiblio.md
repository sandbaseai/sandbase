# Cámara de Diputados LeyesBiblio API: 4 endpoints with pricing and code examples

Call 4 Cámara de Diputados LeyesBiblio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`diputados-gob-mx/law-articles`](../models/diputados-gob-mx/law-articles.md) | Quote a specific article of a Mexican federal law (LIVA, LISR, CFF, ...) or regulation with its effective-version dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=diputados-gob-mx%2Flaw-articles#inspect) |
| [`diputados-gob-mx/law-reforms`](../models/diputados-gob-mx/law-reforms.md) | Track the reform history of Mexican federal laws by LeyesBiblio code. Retrieve modifying decrees, original enactment dates, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=diputados-gob-mx%2Flaw-reforms#inspect) |
| [`diputados-gob-mx/list-laws`](../models/diputados-gob-mx/list-laws.md) | List Mexican federal laws and regulations using query and kind filters to retrieve statute codes, publication dates, and consolidated… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=diputados-gob-mx%2Flist-laws#inspect) |
| [`diputados-gob-mx/recent-updates`](../models/diputados-gob-mx/recent-updates.md) | Find out when a law changed recently and what the change touched, before pulling the article text; or list every DOF publication the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=diputados-gob-mx%2Frecent-updates#inspect) |

## Quick start

[Preview `diputados-gob-mx/law-articles` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=diputados-gob-mx%2Flaw-articles) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "diputados-gob-mx/law-articles", "article": "1o.-A", "code": "LIVA"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
