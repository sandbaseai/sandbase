# ELI Poland API: 4 endpoints with pricing and code examples

Call 4 ELI Poland endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`eli-gov-pl/get-act`](../models/eli-gov-pl/get-act.md) | Look up metadata, validity status, keywords, and official document links for a Polish legislative act by publisher code, publication year,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eli-gov-pl%2Fget-act#inspect) |
| [`eli-gov-pl/get-references`](../models/eli-gov-pl/get-references.md) | Tracing which acts amend, repeal, or form the legal basis of a specific Polish statute or regulation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eli-gov-pl%2Fget-references#inspect) |
| [`eli-gov-pl/list-publishers`](../models/eli-gov-pl/list-publishers.md) | Discovering valid ELI publisher codes and year ranges before searching or retrieving Polish legislation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eli-gov-pl%2Flist-publishers#inspect) |
| [`eli-gov-pl/search-acts`](../models/eli-gov-pl/search-acts.md) | Finding Polish laws, regulations, and announcements matching a topic, year, or publisher with pagination. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=eli-gov-pl%2Fsearch-acts#inspect) |

## Quick start

[Preview `eli-gov-pl/get-act` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=eli-gov-pl%2Fget-act) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eli-gov-pl/get-act", "pos": 10, "publisher": "DU", "year": 1918}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
