# Free Use Bible API API: 4 endpoints with pricing and code examples

Call 4 Free Use Bible API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bible-helloao/get-cross-references`](../models/bible-helloao/get-cross-references.md) | Find related verses or parallel passages for a verse, build a topical Bible study, or support a claim with other scripture. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bible-helloao%2Fget-cross-references#inspect) |
| [`bible-helloao/get-passage`](../models/bible-helloao/get-passage.md) | Quote, look up or check a Bible verse or scripture passage, read a chapter for daily Bible reading or a devotional, or compare… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bible-helloao%2Fget-passage#inspect) |
| [`bible-helloao/list-commentaries`](../models/bible-helloao/list-commentaries.md) | See which commentaries exist and how to cite them before get_commentary, or pick commentators from different traditions to compare. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bible-helloao%2Flist-commentaries#inspect) |
| [`bible-helloao/list-translations`](../models/bible-helloao/list-translations.md) | Find the translation id for a language or a named version before get_passage, or check which public-domain Bibles exist in a language. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bible-helloao%2Flist-translations#inspect) |

## Quick start

[Preview `bible-helloao/get-cross-references` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bible-helloao%2Fget-cross-references) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bible-helloao/get-cross-references", "reference": "John 3:16"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
