# Resmî Gazete API: 3 endpoints with pricing and code examples

Call 3 Resmî Gazete endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`resmigazete-gov-tr/get-document`](../models/resmigazete-gov-tr/get-document.md) | Reading the full text of a Turkish law, regulation, or communique published in HTML on resmigazete.gov.tr. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=resmigazete-gov-tr%2Fget-document#inspect) |
| [`resmigazete-gov-tr/get-issue-by-date`](../models/resmigazete-gov-tr/get-issue-by-date.md) | Retrieving the table of contents and document links for a specific Resmî Gazete publication date. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=resmigazete-gov-tr%2Fget-issue-by-date#inspect) |
| [`resmigazete-gov-tr/get-latest-issue`](../models/resmigazete-gov-tr/get-latest-issue.md) | Monitoring today's Turkish Official Gazette publications and regulatory changes. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=resmigazete-gov-tr%2Fget-latest-issue#inspect) |

## Quick start

[Preview `resmigazete-gov-tr/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=resmigazete-gov-tr%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resmigazete-gov-tr/get-document", "url": "https://www.resmigazete.gov.tr/eskiler/2026/12/20261216-1.pdf"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
