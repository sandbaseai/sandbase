# Gov.pl API: 3 endpoints with pricing and code examples

Call 3 Gov.pl endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gov-pl/get-page`](../models/gov-pl/get-page.md) | Reading the full text, publication date, summary, and links of a specific gov.pl page. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gov-pl%2Fget-page#inspect) |
| [`gov-pl/list-ministries`](../models/gov-pl/list-ministries.md) | Discovering official Polish ministries, their portal slugs, and ministry URLs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gov-pl%2Flist-ministries#inspect) |
| [`gov-pl/search`](../models/gov-pl/search.md) | Finding Polish government services, legal guides, or ministry announcements by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gov-pl%2Fsearch#inspect) |

## Quick start

[Preview `gov-pl/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gov-pl%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-pl/get-page", "url": "https://www.gov.pl/web/cyfryzacja"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
