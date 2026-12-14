# Hugging Face Dataset API: pricing, parameters and code examples

`huggingface/dataset` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One dataset repository: canonical id, author, license(s), task categories, languages, size categories, 30-day and all-time downloads, likes, gating, tags, description, citation, file list, configs, dataset_info…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/dataset"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/dataset', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("huggingface/dataset", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "huggingface/dataset", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/huggingface/dataset` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Alias of repo_id.  |
| `url` | string |  | Alias of repo_id. A huggingface.co or hf.co model or dataset URL. A /tree, /blob or /resolve suffix is ignored except as a card revision.  |
| `name` | string |  | Alias of repo_id.  |
| `repo` | string |  | Alias of repo_id.  |
| `model` | string |  | Alias of repo_id: a model id or a huggingface.co model URL.  |
| `repo_id` | string |  | Hub repository id `owner/name` (e.g. `meta-llama/Llama-3.1-8B-Instruct`), a legacy top-level name (e.g. `bert-base-uncased`), or a huggingface.co / hf.co URL. model, model_id, url, id, name and repo are aliases. Pass…  |
| `model_id` | string |  | Alias of repo_id.  |

## Details

This API retrieves metadata, schema details, and activity metrics for a single Hugging Face dataset repository. It accepts a repository identifier such as an owner/name pair or a full Hugging Face URL. The response includes dataset card data, configurations, feature schemas, split metrics, licensing, and download statistics.

### Use cases

- Inspect dataset schemas, feature data types, and split counts before writing data ingestion pipelines.
- Check repository license types and access restrictions to ensure compliance before model training.
- Monitor community engagement and adoption metrics such as 30-day downloads and like counts.
- Extract file manifests and storage requirements to prepare storage capacity before downloading Parquet splits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/dataset" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repo_id": "rajpurkar/squad"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Alias of repo_id. |
| `model` | string | No | Alias of repo_id: a model id or a huggingface.co model URL. |
| `model_id` | string | No | Alias of repo_id. |
| `name` | string | No | Alias of repo_id. |
| `repo` | string | No | Alias of repo_id. |
| `repo_id` | string | No | Hub repository id `owner/name` (e.g. `meta-llama/Llama-3.1-8B-Instruct`), a legacy top-level name (e.g. `bert-base-uncased`), or a huggingface.co / hf.co URL. model, model_id, url, id, name and repo are aliases. Pass any one; when several are set they must name the same repository. |
| `url` | string | No | Alias of repo_id. A huggingface.co or hf.co model or dataset URL. A /tree, /blob or /resolve suffix is ignored except as a card revision. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author": "rajpurkar",
  "card_data": {
    "annotations_creators": [
      "crowdsourced"
    ],
    "configs": [
      {
        "config_name": "plain_text",
        "data_files": [
          {
            "path": "plain_text/train-*",
            "split": "train"
          }
        ],
        "default": true
      }
    ],
    "dataset_info": {
      "config_name": "plain_text",
      "dataset_size": 89819092,
      "download_size": 16278203,
      "features": [
        {
          "dtype": "string",
          "name": "id"
        }
      ],
      "splits": [
        {
          "name": "train",
          "num_bytes": 79346108,
          "num_examples": 87599
        }
      ]
    },
    "language": [
      "en"
    ],
    "language_creators": [
      "crowdsourced"
    ],
    "license": "cc-by-sa-4.0",
    "multilinguality": [
      "monolingual"
    ],
    "paperswithcode_id": "squad",
    "pretty_name": "SQuAD",
    "size_categories": [
      "10K<n<100K"
    ],
    "source_datasets": [
      "extended|wikipedia"
    ],
    "task_categories": [
      "question-answering"
    ],
    "task_ids": [
      "extractive-qa"
    ],
    "train-eval-index": [
      {
        "col_mapping": {
          "answers": {
            "answer_start": "answer_start",
            "text": "text"
          },
          "context": "context",
          "question": "question"
        },
        "config": "plain_text",
        "metrics": [
          {
            "name": "SQuAD",
            "type": "squad"
          }
        ],
        "splits": {
          "eval_split": "validation",
          "train_split": "train"
        },
        "task": "question-answering",
        "task_id": "extractive_question_answering"
      }
    ]
  },
  "citation": null,
  "configs": [
    {
      "data_files": [
        {
          "path": "plain_text/train-*",
          "split": "train"
        }
      ],
      "name": "plain_text"
    }
  ],
  "created_at": "2022-03-02T23:29:22.000Z",
  "dataset_info": {
    "config_name": "plain_text",
    "dataset_size": 89819092,
    "download_size": 16278203,
    "features": [
      {
        "dtype": "string",
        "name": "id"
      }
    ],
    "splits": [
      {
        "name": "train",
        "num_bytes": 79346108,
        "num_examples": 87599
      }
    ]
  },
  "description": "\n\t\n\t\t\n\t\n\t\n\t\tDataset Card for SQuAD\n\t\n\n\n\t\n\t\t\n\t\n\t\n\t\tDataset Summary\n\t\n\nStanford Question Answering Dataset (SQuAD) is a reading comprehension dataset, consisti...",
  "disabled": false,
  "downloads_30d": 173562,
  "downloads_all_time": 8531136,
  "file_count": 4,
  "files": [
    ".gitattributes"
  ],
  "formats": [
    "parquet"
  ],
  "gated": false,
  "gated_mode": null,
  "id": "rajpurkar/squad",
  "languages": [
    "en"
  ],
  "last_modified": "2024-03-04T13:54:37.000Z",
  "license": "cc-by-sa-4.0",
  "license_link": null,
  "license_name": null,
  "licenses": [
    "cc-by-sa-4.0"
  ],
  "likes": 471,
  "modalities": [
    "text"
  ],
  "observed_at_ms": 1797262644526,
  "paperswithcode_id": "squad",
  "pretty_name": "SQuAD",
  "private": false,
  "requested_repo_id": "rajpurkar/squad",
  "sha": "7b6d24c440a36b6815f21b70d25016731768db1f",
  "size_categories": [
    "10K<n<100K"
  ],
  "source_url": "https://huggingface.co/datasets/rajpurkar/squad",
  "tags": [
    "task_categories:question-answering"
  ],
  "task_categories": [
    "question-answering"
  ],
  "task_ids": [
    "extractive-qa"
  ],
  "trending_score": 0,
  "url": "https://huggingface.co/datasets/rajpurkar/squad",
  "used_storage_bytes": 16279705
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The canonical repository identifier in owner/name format. |
| `license` | The SPDX identifier or name of the dataset license. |
| `downloads_30d` | The number of repository downloads recorded over the preceding 30 days. |
| `downloads_all_time` | The total cumulative number of downloads across the dataset lifetime. |
| `dataset_info.dataset_size` | Total uncompressed size of the dataset content in bytes. |
| `dataset_info.splits[].name` | The name of a dataset partition, such as 'train' or 'validation'. |
| `dataset_info.splits[].num_examples` | The total number of data records or rows in the specified split. |
| `dataset_info.features[].dtype` | The data type string for a specific feature column in the dataset schema. |
| `configs[].data_files[].path` | File paths relative to the repository root that comprise the dataset splits. |
| `gated` | Whether access to the dataset repository requires approval or accepted terms. |

### Notes

- The dataset repository can be specified using `repo_id`, `name`, `id`, `repo`, `model`, `model_id`, or a full Hugging Face `url`.
- When providing a repository URL, subpaths such as `/tree`, `/blob`, or `/resolve` are ignored except when interpreted as card revisions.
- To search or discover multiple repositories matching task tags or keywords, use [huggingface/datasets](/apis/huggingface/datasets).
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/dataset.json`](../../../catalog/models/huggingface/dataset.json) · Store page: https://www.sandbase.ai/model/huggingface/dataset
