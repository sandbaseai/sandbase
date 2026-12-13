# Hugging Face Dataset API: pricing, parameters and code examples

`huggingface/dataset` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One dataset repository: canonical id, author, license(s), task categories, languages, size categories, 30-day and all-time downloads, likes, gating, tags, description, citation, file list, configs, dataset_info…

## Pricing

- **$0.01 per call** (USD)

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

This API retrieves metadata for a single Hugging Face dataset repository, including its author, licensing, download metrics, file inventory, and dataset configurations. It requires specifying a dataset identifier or URL using parameters such as repo_id, url, or id.

### Use cases

- Inspect dataset schema features, configs, and splits before loading data into a pipeline.
- Track usage and community adoption by monitoring 30-day and all-time download counts alongside likes.
- Check licensing, gating, and task category compliance before incorporating a dataset into model training.
- Retrieve the parsed dataset card front matter and file list for programmatic verification.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/dataset" \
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "9c5bb8d4c6a194714b982240a3fdd021fcda8eea1eca222ddc5817791a297d83",
      "capability": "hub/dataset",
      "error": {
        "code": "missing_option",
        "message": "hub/dataset requires one of repo_id or model or model_id or url or id or name or repo.",
        "status": 400
      },
      "feedbackRef": "amBR-SL99E8",
      "feedbackToken": "v1.WyI5YzViYjhkNGM2YTE5NDcxNGI5ODIyNDBhM2ZkZDAyMWZjZGE4ZWVhMWVjYTIyMmRkYzU4MTc3OTFhMjk3ZDgzIiwiaHVnZ2luZ2ZhY2UtY28iLCJodWIvZGF0YXNldCIsMTc5NzE2NzgyN10.9f_Y43...",
      "provider": "huggingface-co"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | A list containing the response metadata and execution status for the requested repository operation. |
| `alexandria[].alexandriaId` | A unique hex-encoded identifier for the execution record. |
| `alexandria[].capability` | The specific capability invoked, which is 'hub/dataset' for this endpoint. |
| `alexandria[].error` | An object describing error details if the request failed or was missing required parameters. |
| `alexandria[].error.code` | A string error code indicating the failure reason, such as 'missing_option'. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 400 for bad input. |
| `alexandria[].feedbackRef` | A short alphanumeric reference code for tracing the request. |
| `alexandria[].provider` | The backend provider fulfilling the request, represented here as 'huggingface-co'. |

### Notes

- You must provide at least one identifier parameter from repo_id, id, model, model_id, name, repo, or url; if multiple are passed, they must refer to the same repository.
- Accepted identifier formats include owner/name (e.g., 'meta-llama/Llama-3.1-8B-Instruct'), legacy top-level names, or full huggingface.co URLs.
- To discover and list repositories rather than querying a single target, see [huggingface/datasets](/apis/huggingface/datasets).
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/dataset.json`](../../../catalog/models/huggingface/dataset.json) · Store page: https://www.sandbase.ai/model/huggingface/dataset
