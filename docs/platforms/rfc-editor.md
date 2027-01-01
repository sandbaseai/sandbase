# RFC Editor API: 7 endpoints with pricing and code examples

Call 7 RFC Editor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rfc-editor/get-citation`](../models/rfc-editor/get-citation.md) | Cite an RFC in the RFC Editor's own reference format. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Fget-citation#inspect) |
| [`rfc-editor/get-rfc`](../models/rfc-editor/get-rfc.md) | You have an RFC number and need its metadata, relationships or which formats exist before calling `get_rfc_text`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Fget-rfc#inspect) |
| [`rfc-editor/get-rfc-errata`](../models/rfc-editor/get-rfc-errata.md) | Check known corrections to an RFC before relying on its text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Fget-rfc-errata#inspect) |
| [`rfc-editor/get-rfc-text`](../models/rfc-editor/get-rfc-text.md) | Read normative text: the whole RFC or one numbered section (framing, handshake, security considerations). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Fget-rfc-text#inspect) |
| [`rfc-editor/get-subseries`](../models/rfc-editor/get-subseries.md) | Resolve `BCP 14` or `STD 90` to its RFCs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Fget-subseries#inspect) |
| [`rfc-editor/list-latest-rfcs`](../models/rfc-editor/list-latest-rfcs.md) | See what was published recently without a query. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Flist-latest-rfcs#inspect) |
| [`rfc-editor/search-rfcs`](../models/rfc-editor/search-rfcs.md) | Find RFC numbers by topic, title words, working group, author or status; then read `get_rfc` or `get_rfc_text` for a number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rfc-editor%2Fsearch-rfcs#inspect) |

## Quick start

[Preview `rfc-editor/get-citation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rfc-editor%2Fget-citation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rfc-editor/get-citation", "rfc_number": "6455"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
