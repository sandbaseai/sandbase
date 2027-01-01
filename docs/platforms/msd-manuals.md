# MSD Manuals API: 6 endpoints with pricing and code examples

Call 6 MSD Manuals endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`msdmanuals/get-topic`](../models/msdmanuals/get-topic.md) | After list_topics or search, to read a topic's metadata and codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msdmanuals%2Fget-topic#inspect) |
| [`msdmanuals/list-chapters`](../models/msdmanuals/list-chapters.md) | To enumerate chapters and get chapter_id values for list_topics, or to see how many topics each chapter holds. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msdmanuals%2Flist-chapters#inspect) |
| [`msdmanuals/list-sections`](../models/msdmanuals/list-sections.md) | Start here to discover the section hierarchy and the section_id values that filter list_chapters and list_topics. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msdmanuals%2Flist-sections#inspect) |
| [`msdmanuals/list-topics`](../models/msdmanuals/list-topics.md) | To build the full topic-name and URL inventory with section/chapter metadata (about 2,800 topics per edition and locale), or the topics of… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msdmanuals%2Flist-topics#inspect) |
| [`msdmanuals/search`](../models/msdmanuals/search.md) | To find topics or other content by keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msdmanuals%2Fsearch#inspect) |
| [`msdmanuals/suggest`](../models/msdmanuals/suggest.md) | To expand a partial word into the site's own search terms before calling search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=msdmanuals%2Fsuggest#inspect) |

## Quick start

[Preview `msdmanuals/get-topic` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=msdmanuals%2Fget-topic) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "msdmanuals/get-topic", "url": "https://www.msdmanuals.com/professional/hematology/anemias-caused-by-deficient-erythropoiesis/myelophthisic-anemia"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
