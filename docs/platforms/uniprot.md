# UniProt API: 3 endpoints with pricing and code examples

Call 3 UniProt endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`uniprot/get`](../models/uniprot/get.md) | After `search` or `map_ids` gives an accession, or when you have one: where a protein is located in the cell and on what evidence, what it… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uniprot%2Fget#inspect) |
| [`uniprot/map-ids`](../models/uniprot/map-ids.md) | Look up UniProtKB accessions from external database IDs or gene symbols. Pass source types, organism filters, and ID lists to receive… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uniprot%2Fmap-ids#inspect) |
| [`uniprot/search`](../models/uniprot/search.md) | Start here to find the UniProt accession of a protein or gene ("human CD52", "insulin receptor", `gene_exact:TP53`), then call `get` for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=uniprot%2Fsearch#inspect) |

## Quick start

[Preview `uniprot/get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=uniprot%2Fget) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "uniprot/get", "accession": "P31358"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
