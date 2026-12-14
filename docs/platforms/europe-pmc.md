# Europe PMC API: 4 endpoints with pricing and code examples

Call 4 Europe PMC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`europepmc/annotations`](../models/europepmc/annotations.md) | After `search` or `get`, to list the genes, diseases, chemicals, organisms or accessions an article discusses with machine-readable IDs,… | about $0.01 per call |
| [`europepmc/full-text`](../models/europepmc/full-text.md) | Read an article's methods, results or data-availability statement when `search` or `get` shows `full_text: available`. | about $0.01 per call |
| [`europepmc/get`](../models/europepmc/get.md) | Read one paper's abstract and metadata, check whether it was retracted or has a published version, or find which grants funded it. | about $0.01 per call |
| [`europepmc/search`](../models/europepmc/search.md) | Start here to find papers or preprints on a topic, method, gene, dataset or grant, then call `get` for the abstract and full record,… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europepmc/annotations"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
