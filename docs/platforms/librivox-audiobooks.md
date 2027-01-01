# LibriVox audiobooks API: 5 endpoints with pricing and code examples

Call 5 LibriVox audiobooks endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`librivox/advanced-search`](../models/librivox/advanced-search.md) | Search by reader name or keyword, restrict to complete or in-progress projects, or search solo/group projects; use search_audiobooks for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=librivox%2Fadvanced-search#inspect) |
| [`librivox/get-audiobook`](../models/librivox/get-audiobook.md) | After search_audiobooks (or with a known numeric project id) to get chapters, MP3 links and reader ids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=librivox%2Fget-audiobook#inspect) |
| [`librivox/get-author`](../models/librivox/get-author.md) | Resolve an author id seen in a book record or a catalogue /author/{id} link, or find author ids by surname before filtering… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=librivox%2Fget-author#inspect) |
| [`librivox/list-reader-works`](../models/librivox/list-reader-works.md) | Given a reader id (from get_audiobook sections[].readers[].reader_id or a https://librivox.org/reader/{id} URL) to list the projects they… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=librivox%2Flist-reader-works#inspect) |
| [`librivox/search-audiobooks`](../models/librivox/search-audiobooks.md) | Find audiobook ids and catalogue URLs by title, author or genre, or list recently catalogued projects; follow with get_audiobook for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=librivox%2Fsearch-audiobooks#inspect) |

## Quick start

[Preview `librivox/advanced-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=librivox%2Fadvanced-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "librivox/advanced-search", "title": "Count of Monte Cristo"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
