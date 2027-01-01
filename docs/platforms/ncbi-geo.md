# NCBI GEO API: 4 endpoints with pricing and code examples

Call 4 NCBI GEO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`geo-ncbi-nlm-nih/platform`](../models/geo-ncbi-nlm-nih/platform.md) | You have a GPL accession (from a series or sample) and need to know which array or sequencer it is and how widely it was used; search with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geo-ncbi-nlm-nih%2Fplatform#inspect) |
| [`geo-ncbi-nlm-nih/sample`](../models/geo-ncbi-nlm-nih/sample.md) | You have a GSM accession (from a series' `samples`) and need what was measured: tissue, cell type, treatment, disease state, protocols or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geo-ncbi-nlm-nih%2Fsample#inspect) |
| [`geo-ncbi-nlm-nih/search`](../models/geo-ncbi-nlm-nih/search.md) | Start here to find GEO accessions for a disease, gene, tissue, organism, assay or platform; then call `series` for the design, samples and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geo-ncbi-nlm-nih%2Fsearch#inspect) |
| [`geo-ncbi-nlm-nih/series`](../models/geo-ncbi-nlm-nih/series.md) | You have a GSE accession (from `search`, a paper or a GEO URL) and need its design, samples, publications or downloadable files. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geo-ncbi-nlm-nih%2Fseries#inspect) |

## Quick start

[Preview `geo-ncbi-nlm-nih/platform` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=geo-ncbi-nlm-nih%2Fplatform) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "geo-ncbi-nlm-nih/platform", "accession": "GPL25244"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
