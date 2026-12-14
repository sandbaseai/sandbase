# Hugging Face Datasets API: pricing, parameters and code examples

`huggingface/datasets` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search and list datasets by free text, author, task category, language, license, size category and tags, sorted by downloads, likes, trending, last modified or created; up to 100 per page with an opaque cursor.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/datasets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/datasets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("huggingface/datasets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "huggingface/datasets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/huggingface/datasets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort key; always descending.  |
| `tags` | array |  | Additional Hub tag filters, e.g. `arxiv:2312.15503`.  |
| `task` | string |  | Task category, e.g. `question-answering`, `text-classification`, `image-classification`.  |
| `limit` | number |  | Limit.  |
| `author` | string |  | Owner user or organization, e.g. `openai`.  |
| `cursor` | string |  | Opaque `next_cursor` from the previous page.  |
| `search` | string |  | Free-text match on the repository id.  |
| `license` | string |  | License identifier, e.g. `apache-2.0`, `mit`, `llama3.1`.  |
| `language` | string |  | Language code tag, e.g. `en`, `fr`.  |
| `size_category` | string |  | Size bucket, e.g. `10K<n<100K`, `1M<n<10M`.  |

## Details

This API searches and retrieves Hugging Face datasets based on criteria such as text query, author, language, task category, license, size category, and tags. It returns a paginated list of matching dataset repositories along with their download metrics, like counts, licensing details, and associated task metadata. All filter parameters are optional.

### Use cases

- Find open-source text classification datasets under permissive licenses like Apache 2.0 or MIT.
- Identify trending or heavily downloaded robotics datasets for machine learning research.
- Track datasets created by a specific organization or author user.
- Filter corpora by language code and dataset size tier for training language models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/datasets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `author` | string | No | Owner user or organization, e.g. `openai`. |
| `cursor` | string | No | Opaque `next_cursor` from the previous page. |
| `language` | string | No | Language code tag, e.g. `en`, `fr`. |
| `license` | string | No | License identifier, e.g. `apache-2.0`, `mit`, `llama3.1`. |
| `limit` | number | No | Limit. |
| `search` | string | No | Free-text match on the repository id. |
| `size_category` | string | No | Size bucket, e.g. `10K<n<100K`, `1M<n<10M`. |
| `sort` | string | No | Sort key; always descending. |
| `tags` | array<string> | No | Additional Hub tag filters, e.g. `arxiv:2312.15503`. |
| `task` | string | No | Task category, e.g. `question-answering`, `text-classification`, `image-classification`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "has_more": true,
  "next_cursor": "eyIkb3IiOlt7ImRvd25sb2FkcyI6MTQ4MzA0MywiX2lkIjp7IiRndCI6IjY5ZTIyMDAzODQwOTVlODI1N2ZlNWJlMiJ9fSx7ImRvd25sb2FkcyI6eyIkbHQiOjE0ODMwNDN9fSx7ImRvd25sb2FkcyI6bnVsb...",
  "observed_at_ms": 1797167827105,
  "query": {
    "author": null,
    "cursor": null,
    "language": null,
    "library": null,
    "license": null,
    "limit": 20,
    "search": null,
    "size_category": null,
    "sort": "downloads",
    "tags": null,
    "task": null
  },
  "results": [
    {
      "author": "agibot-world",
      "created_at": "2026-03-11T02:40:06.000Z",
      "description": "\n\n\n\t\n\t\t\n\t\n\t\n\t\tAgiBot World 2026\n\t\n\nReal-World Embodied Intelligence Dataset\n\n\n\n\n\n\n\n\n\n\n\n\n\t\n\t\t\n\t\n\t\n\t\tOverview\n\t\n\nAs robotics research advances into real-world ...",
      "downloads_30d": 5157160,
      "downloads_all_time": 7740313,
      "formats": [
        "imagefolder"
      ],
      "gated": false,
      "gated_mode": null,
      "id": "agibot-world/AgiBotWorld2026",
      "languages": [
        "en"
      ],
      "last_modified": "2026-10-24T13:41:37.000Z",
      "license": "cc-by-nc-sa-4.0",
      "license_link": null,
      "license_name": null,
      "licenses": [
        "cc-by-nc-sa-4.0"
      ],
      "likes": 113,
      "modalities": [
        "image"
      ],
      "pretty_name": "AgiBot World 2026",
      "private": false,
      "size_categories": [
        "1K<n<10K"
      ],
      "tags": [
        "task_categories:robotics"
      ],
      "task_categories": [
        "robotics"
      ],
      "task_ids": [],
      "trending_score": 4,
      "url": "https://huggingface.co/datasets/agibot-world/AgiBotWorld2026"
    }
  ],
  "source_url": "https://huggingface.co/api/datasets?sort=downloads&direction=-1&limit=20&expand=downloads&expand=downloadsAllTime&expand=likes&expand=cardData&expand=tags&ex..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of dataset records returned in the current response page. |
| `has_more` | Boolean indicator showing whether additional pages of dataset results are available. |
| `next_cursor` | Opaque cursor string to pass into the subsequent request to fetch the next page of results. |
| `results[].id` | The unique Hugging Face repository identifier in author/dataset-name format. |
| `results[].downloads_30d` | Total number of times the dataset was downloaded over the previous 30-day window. |
| `results[].downloads_all_time` | Total lifetime download count for the dataset repository. |
| `results[].likes` | Total number of likes the dataset repository has received from community users. |
| `results[].license` | Primary license identifier applied to the dataset, such as cc-by-nc-sa-4.0 or apache-2.0. |
| `results[].task_categories[]` | List of standardized machine learning task categories associated with the dataset, such as robotics or text-generation. |
| `results[].size_categories[]` | Size range classification bucket representing the row or sample count, such as 1K<n<10K or n>1T. |

### Notes

- Pagination relies on the opaque `next_cursor` string returned in the response, which should be passed into the `cursor` request parameter.
- Sorting is always descending based on the selected `sort` key, defaulting to `downloads`.
- Detailed repository file lists or metadata can be explored further using [huggingface/dataset](/apis/huggingface/dataset), and model equivalents are available via [huggingface/models](/apis/huggingface/models).
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/datasets.json`](../../../catalog/models/huggingface/datasets.json) · Store page: https://www.sandbase.ai/model/huggingface/datasets
