# Wikipedia API: 10 endpoints with pricing and code examples

Call 10 Wikipedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`wikipedia/article`](../models/wikipedia/article.md) | Look up full content, metadata, sections, categories, and references for a Wikipedia article using its page link. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wikipedia%2Farticle#inspect) |
| [`wikipedia/article-search`](../models/wikipedia/article-search.md) | Search Wikipedia articles matching a keyword across language editions and get snippets, URLs, word counts, and relevance ranks. | [$0.11975 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wikipedia%2Farticle-search#inspect) |
| [`wikipedia/category-members`](../models/wikipedia/category-members.md) | List articles and subcategories belonging to a specified Wikipedia category. | [$0.129583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wikipedia%2Fcategory-members#inspect) |
| [`wikipedia/langlinks`](../models/wikipedia/langlinks.md) | List all alternate language editions of a given Wikipedia article along with their localized titles, URLs, and language names. | [$0.001062 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wikipedia%2Flanglinks#inspect) |
| [`wikipedia/reference-languages`](../models/wikipedia/reference-languages.md) | List the language codes Wikimedia projects use, with names and writing direction, to choose the language option or build a project… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=wikipedia%2Freference-languages#inspect) |
| [`wikipedia/reference-projects`](../models/wikipedia/reference-projects.md) | List the Wikimedia projects available for lookup, to find the project identifier for a language and project type, such as `ptwiki` for… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=wikipedia%2Freference-projects#inspect) |
| [`wikipedia/summary`](../models/wikipedia/summary.md) | Get the opening summary, descriptive metadata, coordinates, and preview images for a Wikipedia article using its URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=wikipedia%2Fsummary#inspect) |
| [`wikipedia/wikidata-item`](../models/wikipedia/wikidata-item.md) | Read a Wikidata item by QID: labels, descriptions and aliases in every language, all statements (property values with qualifiers and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wikipedia%2Fwikidata-item#inspect) |
| [`wikipedia/wikidata-labels`](../models/wikipedia/wikidata-labels.md) | Get the name of a Wikidata item or property in every language, keyed by language code. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wikipedia%2Fwikidata-labels#inspect) |
| [`wikipedia/wikidata-property`](../models/wikipedia/wikidata-property.md) | Read a Wikidata property by PID: its labels, descriptions, datatype and statements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wikipedia%2Fwikidata-property#inspect) |

## Quick start

[Preview `wikipedia/article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wikipedia%2Farticle) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/article", "url": "https://en.wikipedia.org/wiki/Mount_Everest"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
