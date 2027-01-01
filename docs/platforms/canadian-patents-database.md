# Canadian Patents Database API: 2 endpoints with pricing and code examples

Call 2 Canadian Patents Database endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`brevets-patents-ic-gc-ca/get-patent`](../models/brevets-patents-ic-gc-ca/get-patent.md) | You have a CA patent or application number (from search_patents or a CPD URL) and need its bibliographic data, status, abstract, history… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brevets-patents-ic-gc-ca%2Fget-patent#inspect) |
| [`brevets-patents-ic-gc-ca/search-patents`](../models/brevets-patents-ic-gc-ca/search-patents.md) | Start here to find patent numbers by keyword, title, inventor, applicant or owner name, IPC class, PCT or international publication… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=brevets-patents-ic-gc-ca%2Fsearch-patents#inspect) |

## Quick start

[Preview `brevets-patents-ic-gc-ca/get-patent` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=brevets-patents-ic-gc-ca%2Fget-patent) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "brevets-patents-ic-gc-ca/get-patent", "patent_number": "2959893"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
