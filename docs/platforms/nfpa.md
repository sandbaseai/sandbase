# NFPA API: 3 endpoints with pricing and code examples

Call 3 NFPA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nfpa/get-page`](../models/nfpa/get-page.md) | Reading structured content from any NFPA codes & standards overview, development process, or technical committee page. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nfpa%2Fget-page#inspect) |
| [`nfpa/get-standard`](../models/nfpa/get-standard.md) | Checking the current edition, next revision cycle, status, and committee membership openings for a specific NFPA code or standard. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nfpa%2Fget-standard#inspect) |
| [`nfpa/list-committee-resources`](../models/nfpa/list-committee-resources.md) | Finding NFPA technical committee application workflows, Standards Council award nominations, and committee governance resources. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nfpa%2Flist-committee-resources#inspect) |

## Quick start

[Preview `nfpa/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nfpa%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nfpa/get-page", "url": "https://www.nfpa.org/for-professionals/codes-and-standards/list-of-codes-and-standards"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
