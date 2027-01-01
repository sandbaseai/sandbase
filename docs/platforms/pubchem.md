# PubChem API: 6 endpoints with pricing and code examples

Call 6 PubChem endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pubchem-ncbi-nlm-nih/bioassays`](../models/pubchem-ncbi-nlm-nih/bioassays.md) | Which assays a compound was tested in and what they found, across all PubChem depositors including high-throughput screens ChEMBL does not… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubchem-ncbi-nlm-nih%2Fbioassays#inspect) |
| [`pubchem-ncbi-nlm-nih/get`](../models/pubchem-ncbi-nlm-nih/get.md) | Read a compound's identity and computed properties once you have a CID, name or structure, or to map between CAS, ChEMBL, DrugBank, UNII… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubchem-ncbi-nlm-nih%2Fget#inspect) |
| [`pubchem-ncbi-nlm-nih/patents`](../models/pubchem-ncbi-nlm-nih/patents.md) | Which patents mention a compound, how its patenting spreads across offices, or a list of publication numbers to read on Google Patents. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubchem-ncbi-nlm-nih%2Fpatents#inspect) |
| [`pubchem-ncbi-nlm-nih/search`](../models/pubchem-ncbi-nlm-nih/search.md) | Start here to turn a drug, chemical or structure into a PubChem CID for get, similar, bioassays, targets and patents. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubchem-ncbi-nlm-nih%2Fsearch#inspect) |
| [`pubchem-ncbi-nlm-nih/similar`](../models/pubchem-ncbi-nlm-nih/similar.md) | Find analogues, derivatives, salts-free relatives or scaffold matches of a known compound. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubchem-ncbi-nlm-nih%2Fsimilar#inspect) |
| [`pubchem-ncbi-nlm-nih/targets`](../models/pubchem-ncbi-nlm-nih/targets.md) | What a compound hits: its primary and off-targets across all PubChem depositors, for target profiling or selectivity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pubchem-ncbi-nlm-nih%2Ftargets#inspect) |

## Quick start

[Preview `pubchem-ncbi-nlm-nih/bioassays` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pubchem-ncbi-nlm-nih%2Fbioassays) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pubchem-ncbi-nlm-nih/bioassays", "cid": 5291}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
