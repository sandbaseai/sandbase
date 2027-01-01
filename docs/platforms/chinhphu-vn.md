# Chinhphu.vn API: 3 endpoints with pricing and code examples

Call 3 Chinhphu.vn endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`chinhphu-vn/get-legal-document`](../models/chinhphu-vn/get-legal-document.md) | Retrieving issuing agency, signer, effective date, abstract, and signed PDF download URL for a Vietnamese decree or circular. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=chinhphu-vn%2Fget-legal-document#inspect) |
| [`chinhphu-vn/list-legal-documents`](../models/chinhphu-vn/list-legal-documents.md) | List Vietnamese legal normative documents, including decrees and decisions. Filter records newest first by keyword query, document code,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=chinhphu-vn%2Flist-legal-documents#inspect) |
| [`chinhphu-vn/list-news`](../models/chinhphu-vn/list-news.md) | List English news articles from the Vietnam Government Portal. Filter policy changes and central announcements by keyword query, section,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=chinhphu-vn%2Flist-news#inspect) |

## Quick start

[Preview `chinhphu-vn/get-legal-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=chinhphu-vn%2Fget-legal-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "chinhphu-vn/get-legal-document", "document": "220567"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
