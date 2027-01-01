# US DOL Labor Certification API: 4 endpoints with pricing and code examples

Call 4 US DOL Labor Certification endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dol/case`](../models/dol/case.md) | You have an OFLC case number and need its status, employer, job, worksite and wages. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dol%2Fcase#inspect) |
| [`dol/disclosure-files`](../models/dol/disclosure-files.md) | Find which fiscal years and quarters are available before searching, or get the official file URL for a program and period. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dol%2Fdisclosure-files#inspect) |
| [`dol/search-filings`](../models/dol/search-filings.md) | Find what an employer filed and the wages it reported for H-1B, PERM or prevailing wage cases. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dol%2Fsearch-filings#inspect) |
| [`dol/wage-stats`](../models/dol/wage-stats.md) | Benchmark what employers report paying for a role in an area, from H-1B LCA, PERM or prevailing wage records. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dol%2Fwage-stats#inspect) |

## Quick start

[Preview `dol/case` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dol%2Fcase) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dol/case", "case_number": "I-200-25266-329729"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
