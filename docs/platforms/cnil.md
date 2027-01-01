# CNIL API: 3 endpoints with pricing and code examples

Call 3 CNIL endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cnil-fr/get-article`](../models/cnil-fr/get-article.md) | Reading the full text of a specific cnil.fr GDPR guidance page or announcement. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cnil-fr%2Fget-article#inspect) |
| [`cnil-fr/list-news`](../models/cnil-fr/list-news.md) | Monitoring the latest French Data Protection Authority (CNIL) announcements and GDPR guidance. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cnil-fr%2Flist-news#inspect) |
| [`cnil-fr/list-sanctions`](../models/cnil-fr/list-sanctions.md) | Researching CNIL GDPR fines, injunctions, enforcement trends, and Legifrance deliberation links by year or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=cnil-fr%2Flist-sanctions#inspect) |

## Quick start

[Preview `cnil-fr/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cnil-fr%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cnil-fr/get-article", "url": "https://www.cnil.fr/fr/decisions-automatisees-quelles-regles"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
