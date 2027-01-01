# Brazil Federal Legislation API: 4 endpoints with pricing and code examples

Call 4 Brazil Federal Legislation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`planalto-gov-br/get-constitution`](../models/planalto-gov-br/get-constitution.md) | Reading an article (such as Art. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=planalto-gov-br%2Fget-constitution#inspect) |
| [`planalto-gov-br/get-statute`](../models/planalto-gov-br/get-statute.md) | Reading the full text or a specific article of a Brazilian federal law, complementary law, decree, provisional measure, or code from its… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=planalto-gov-br%2Fget-statute#inspect) |
| [`planalto-gov-br/list-acts`](../models/planalto-gov-br/list-acts.md) | Browsing or searching Brazilian federal laws, complementary laws, presidential decrees, or provisional measures by year or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=planalto-gov-br%2Flist-acts#inspect) |
| [`planalto-gov-br/list-codes`](../models/planalto-gov-br/list-codes.md) | Finding the official URL and act reference for a major Brazilian federal code before fetching its text with get_statute. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=planalto-gov-br%2Flist-codes#inspect) |

## Quick start

[Preview `planalto-gov-br/get-constitution` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=planalto-gov-br%2Fget-constitution) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "planalto-gov-br/get-constitution"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
