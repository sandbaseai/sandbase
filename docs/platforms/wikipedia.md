# Wikipedia API: 5 endpoints with pricing and code examples

Call 5 Wikipedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`wikipedia/reference-languages`](../models/wikipedia/reference-languages.md) | List the language codes Wikimedia projects use, with names and writing direction, to choose the language option or build a project… | about $0.001 per call |
| [`wikipedia/reference-projects`](../models/wikipedia/reference-projects.md) | List the Wikimedia projects available for lookup, to find the project identifier for a language and project type, such as `ptwiki` for… | about $0.001 per call |
| [`wikipedia/wikidata-item`](../models/wikipedia/wikidata-item.md) | Read a Wikidata item by QID: labels, descriptions and aliases in every language, all statements (property values with qualifiers and… | about $0.002 per call |
| [`wikipedia/wikidata-labels`](../models/wikipedia/wikidata-labels.md) | Get the name of a Wikidata item or property in every language, keyed by language code. | about $0.002 per call |
| [`wikipedia/wikidata-property`](../models/wikipedia/wikidata-property.md) | Read a Wikidata property by PID: its labels, descriptions, datatype and statements. | about $0.002 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/reference-languages"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
