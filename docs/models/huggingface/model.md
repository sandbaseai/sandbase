# Hugging Face Model API: pricing, parameters and code examples

`huggingface/model` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score, gating, tags, languages, base models, training datasets, file list, safetensors…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/model"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/model', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("huggingface/model", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "huggingface/model", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/huggingface/model` with the body above minus `model`.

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

One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score, gating, tags, languages, base models, training datasets, file list, safetensors parameter counts, config architecture, inference providers and the parsed model-card front matter.

### When to use

One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score, gating, tags, languages, base models, training datasets, file list, safetensors parameter counts, config architecture, inference providers and the parsed model-card front matter.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/model" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "architectures": [
    "BertForMaskedLM"
  ],
  "author": "google-bert",
  "base_models": [],
  "card_data": {
    "datasets": [
      "bookcorpus"
    ],
    "language": "en",
    "license": "apache-2.0",
    "tags": [
      "exbert"
    ]
  },
  "created_at": "2022-03-02T23:29:04.000Z",
  "datasets": [
    "bookcorpus"
  ],
  "disabled": false,
  "downloads_30d": 46435111,
  "downloads_all_time": 3226212301,
  "file_count": 16,
  "files": [
    ".gitattributes"
  ],
  "gated": false,
  "gated_mode": null,
  "id": "google-bert/bert-base-uncased",
  "inference_providers": [
    {
      "provider": "hf-inference",
      "provider_model_id": "google-bert/bert-base-uncased",
      "status": "live",
      "task": "fill-mask"
    }
  ],
  "languages": [
    "en"
  ],
  "last_modified": "2024-02-19T11:06:12.000Z",
  "library_name": "transformers",
  "license": "apache-2.0",
  "license_link": null,
  "license_name": null,
  "licenses": [
    "apache-2.0"
  ],
  "likes": 3337,
  "model_type": "bert",
  "observed_at_ms": 1789431350661,
  "pipeline_tag": "fill-mask",
  "private": false,
  "requested_repo_id": "google-bert/bert-base-uncased",
  "safetensors": {
    "parameters_by_dtype": {
      "F32": 110106428
    },
    "total_parameters": 110106428
  },
  "sha": "86b5e0934494bd15c9632b12f734a8a67f723594",
  "source_url": "https://huggingface.co/google-bert/bert-base-uncased",
  "tags": [
    "transformers"
  ],
  "transformers_info": {
    "auto_model": "AutoModelForMaskedLM",
    "pipeline_tag": "fill-mask",
    "processor": "AutoTokenizer"
  },
  "trending_score": 190,
  "url": "https://huggingface.co/google-bert/bert-base-uncased",
  "used_storage_bytes": 6722260570
}
```

### Notes

- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/model.json`](../../../catalog/models/huggingface/model.json) · Store page: https://www.sandbase.ai/model/huggingface/model
