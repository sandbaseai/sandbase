# ClinVar API: 2 endpoints with pricing and code examples

Call 2 ClinVar endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`clinvar-ncbi-nlm-nih/get`](../models/clinvar-ncbi-nlm-nih/get.md) | When you have one variant (accession, ClinVar URL, rsID or HGVS) and need its clinical classification with the evidence behind it: who… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinvar-ncbi-nlm-nih%2Fget#inspect) |
| [`clinvar-ncbi-nlm-nih/search`](../models/clinvar-ncbi-nlm-nih/search.md) | To find ClinVar variants and how they are classified: the pathogenic variants in a gene, those reviewed by an expert panel, ClinVar's… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clinvar-ncbi-nlm-nih%2Fsearch#inspect) |

## Quick start

[Preview `clinvar-ncbi-nlm-nih/get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=clinvar-ncbi-nlm-nih%2Fget) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinvar-ncbi-nlm-nih/get", "variant": "VCV000017661"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
