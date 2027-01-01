# impots.gouv.fr API: 3 endpoints with pricing and code examples

Call 3 impots.gouv.fr endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`impots-gouv-fr/get-article`](../models/impots-gouv-fr/get-article.md) | Reading the full text, breadcrumbs, publication date, and PDF links of a specific impots.gouv.fr article. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=impots-gouv-fr%2Fget-article#inspect) |
| [`impots-gouv-fr/list-news`](../models/impots-gouv-fr/list-news.md) | Monitoring recent French tax deadlines, regulatory changes, and DGFiP announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=impots-gouv-fr%2Flist-news#inspect) |
| [`impots-gouv-fr/search-guidance`](../models/impots-gouv-fr/search-guidance.md) | Searching French personal, business, or international tax guidance (TVA, impot sur le revenu, CFE, etc.) on impots.gouv.fr. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=impots-gouv-fr%2Fsearch-guidance#inspect) |

## Quick start

[Preview `impots-gouv-fr/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=impots-gouv-fr%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "impots-gouv-fr/get-article", "url": "https://www.impots.gouv.fr/particulier/plusieurs-taux-de-tva"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
