# Hugging Face Model API: pricing, parameters and code examples

`huggingface/model` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One model repository: canonical id, author, license(s), pipeline tag, library, 30-day and all-time downloads, likes, trending score, gating, tags, languages, base models, training datasets, file list, safetensors…

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "74ba28a5c6b936215683ec8cd61d3dd4bdac272e289454314f3718d6abf259a3",
      "capability": "hub/model",
      "error": {
        "code": "missing_option",
        "message": "hub/model requires one of repo_id or model or model_id or url or id or name or repo.",
        "status": 400
      },
      "feedbackRef": "anxQlh113TQ",
      "feedbackToken": "v1.WyI3NGJhMjhhNWM2YjkzNjIxNTY4M2VjOGNkNjFkM2RkNGJkYWMyNzJlMjg5NDU0MzE0ZjM3MThkNmFiZjI1OWEzIiwiaHVnZ2luZ2ZhY2UtY28iLCJodWIvbW9kZWwiLDE3OTcxNjc4Mjdd.X52jAqIFO...",
      "provider": "huggingface-co"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Hugging Face through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/model.json`](../../../catalog/models/huggingface/model.json) · Store page: https://www.sandbase.ai/model/huggingface/model
