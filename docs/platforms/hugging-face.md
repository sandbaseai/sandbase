# Hugging Face API: 8 endpoints with pricing and code examples

Call 8 Hugging Face endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`huggingface/card`](../models/huggingface/card.md) | The README model or dataset card of one repository at a revision: raw YAML front matter, markdown body, section headings, word count and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huggingface%2Fcard#inspect) |
| [`huggingface/daily-papers`](../models/huggingface/daily-papers.md) | List ranked daily academic papers from Hugging Face for a specified date or the latest issue. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=huggingface%2Fdaily-papers#inspect) |
| [`huggingface/dataset`](../models/huggingface/dataset.md) | One dataset repository: canonical id, author, license(s), task categories, languages, size categories, 30-day and all-time downloads,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huggingface%2Fdataset#inspect) |
| [`huggingface/datasets`](../models/huggingface/datasets.md) | Search and list datasets by free text, author, task category, language, license, size category and tags, sorted by downloads, likes,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huggingface%2Fdatasets#inspect) |
| [`huggingface/model`](../models/huggingface/model.md) | One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huggingface%2Fmodel#inspect) |
| [`huggingface/models`](../models/huggingface/models.md) | Search and list models by free text, author, task (pipeline tag), library, language, license and tags, sorted by downloads, likes,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=huggingface%2Fmodels#inspect) |
| [`huggingface/search-spaces`](../models/huggingface/search-spaces.md) | Search public Hugging Face Spaces by keyword or author handle. Returns hosted application details including running app URLs, like counts,… | [$0.010791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=huggingface%2Fsearch-spaces#inspect) |
| [`huggingface/user-info`](../models/huggingface/user-info.md) | Look up profile metadata and asset statistics for a Hugging Face user or organization using an account handle or profile link. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=huggingface%2Fuser-info#inspect) |

## Quick start

[Preview `huggingface/card` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=huggingface%2Fcard) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/card", "repo_id": "google-bert/bert-base-uncased"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
