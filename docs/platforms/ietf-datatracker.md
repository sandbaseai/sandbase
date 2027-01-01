# IETF Datatracker API: 3 endpoints with pricing and code examples

Call 3 IETF Datatracker endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ietf/get-document`](../models/ietf/get-document.md) | Look up abstract text, standardization level, stream, and page count for any IETF RFC or Internet-Draft using a single document name. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ietf%2Fget-document#inspect) |
| [`ietf/search-documents`](../models/ietf/search-documents.md) | Finding RFCs or Internet-Drafts on a protocol or topic such as QUIC, HTTP/3, TLS, OAuth, or BGP. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ietf%2Fsearch-documents#inspect) |
| [`ietf/search-groups`](../models/ietf/search-groups.md) | Finding IETF working group charters, mailing lists, archives, and status for a protocol area. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ietf%2Fsearch-groups#inspect) |

## Quick start

[Preview `ietf/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ietf%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ietf/get-document", "name": "rfc9110"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
