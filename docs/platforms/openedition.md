# OpenEdition API: 4 endpoints with pricing and code examples

Call 4 OpenEdition endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openedition/get-article`](../models/openedition/get-article.md) | To read structured bibliographic metadata and text from a journals.openedition.org or books.openedition.org URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openedition%2Fget-article#inspect) |
| [`openedition/list-journals`](../models/openedition/list-journals.md) | To browse or search OpenEdition's directory of open-access journals. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openedition%2Flist-journals#inspect) |
| [`openedition/list-oai-records`](../models/openedition/list-oai-records.md) | To retrieve structured bibliographic records for a specific OpenEdition journal or book collection via OAI-PMH. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openedition%2Flist-oai-records#inspect) |
| [`openedition/search-publications`](../models/openedition/search-publications.md) | To search OpenEdition's open-access humanities and social sciences publications by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openedition%2Fsearch-publications#inspect) |

## Quick start

[Preview `openedition/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openedition%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openedition/get-article", "url": "https://journals.openedition.org/cybergeo/43688"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
