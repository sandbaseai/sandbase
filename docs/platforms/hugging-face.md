# Hugging Face API: 5 endpoints with pricing and code examples

Call 5 Hugging Face endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`huggingface/card`](../models/huggingface/card.md) | The README model or dataset card of one repository at a revision: raw YAML front matter, markdown body, section headings, word count and… | about $0.01 per call |
| [`huggingface/dataset`](../models/huggingface/dataset.md) | One dataset repository: canonical id, author, license(s), task categories, languages, size categories, 30-day and all-time downloads,… | about $0.01 per call |
| [`huggingface/datasets`](../models/huggingface/datasets.md) | Search and list datasets by free text, author, task category, language, license, size category and tags, sorted by downloads, likes,… | about $0.01 per call |
| [`huggingface/model`](../models/huggingface/model.md) | One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score,… | about $0.01 per call |
| [`huggingface/models`](../models/huggingface/models.md) | Search and list models by free text, author, task (pipeline tag), library, language, license and tags, sorted by downloads, likes,… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/card"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
