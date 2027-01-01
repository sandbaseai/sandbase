# Europe PMC API: 4 endpoints with pricing and code examples

Call 4 Europe PMC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`europepmc/annotations`](../models/europepmc/annotations.md) | Get text-mined biomedical annotations and relationships from Europe PMC research articles by article ID or URL, filtered by section and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=europepmc%2Fannotations#inspect) |
| [`europepmc/full-text`](../models/europepmc/full-text.md) | Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=europepmc%2Ffull-text#inspect) |
| [`europepmc/get`](../models/europepmc/get.md) | Read one paper's abstract and metadata, check whether it was retracted or has a published version, or find which grants funded it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=europepmc%2Fget#inspect) |
| [`europepmc/search`](../models/europepmc/search.md) | Start here to find papers or preprints on a topic, method, gene, dataset or grant, then call `get` for the abstract and full record,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=europepmc%2Fsearch#inspect) |

## Quick start

[Preview `europepmc/annotations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=europepmc%2Fannotations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/annotations", "id": "PMC3257301"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
