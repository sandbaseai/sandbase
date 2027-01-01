# note.com API: 4 endpoints with pricing and code examples

Call 4 note.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`note/get-creator`](../models/note/get-creator.md) | Inspect a note.com creator profile by handle (urlname) or https://note.com/{urlname} URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=note%2Fget-creator#inspect) |
| [`note/get-note`](../models/note/get-note.md) | Get plain text content, metadata, author profiles, and engagement metrics for a note.com post by submitting a note key or article URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=note%2Fget-note#inspect) |
| [`note/list-creator-notes`](../models/note/list-creator-notes.md) | Browse or paginate a creator's published note.com articles. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=note%2Flist-creator-notes#inspect) |
| [`note/search-notes`](../models/note/search-notes.md) | Find Japanese creator articles, essays, or technical posts on note.com matching a keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=note%2Fsearch-notes#inspect) |

## Quick start

[Preview `note/get-creator` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=note%2Fget-creator) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "note/get-creator", "urlname": "info"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
