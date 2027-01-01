# Sefaria API: 3 endpoints with pricing and code examples

Call 3 Sefaria endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`sefaria/get-commentary`](../models/sefaria/get-commentary.md) | Use for 'what does Rashi say on Genesis 1:1', a Jewish commentary on a Bible verse, or to cite a commentator with author and date. | variable (reference: $0.01) |
| [`sefaria/get-links`](../models/sefaria/get-links.md) | Use to find which commentators discuss a verse, where the Talmud or Midrash cites a Bible verse, or parallel passages. | variable (reference: $0.01) |
| [`sefaria/get-text`](../models/sefaria/get-text.md) | Use for a Bible verse or chapter in Hebrew or English, a Torah portion, a Talmud daf or any Jewish source by its citation, and to check a… | variable (reference: $0.01) |

## Quick start

[Preview `sefaria/get-commentary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sefaria%2Fget-commentary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sefaria/get-commentary", "commentator": "Rashi", "ref": "Genesis 1:1"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
