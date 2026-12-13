# Hugging Face Card API: pricing, parameters and code examples

`huggingface/card` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

The README model or dataset card of one repository at a revision: raw YAML front matter, markdown body, section headings, word count and the Hub's parsed card data, plus license and gating.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/card"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/card', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("huggingface/card", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "huggingface/card", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/huggingface/card` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Alias of repo_id.  |
| `url` | string |  | Alias of repo_id. A huggingface.co or hf.co model or dataset URL. A /tree, /blob or /resolve revision is used when revision is omitted.  |
| `name` | string |  | Alias of repo_id.  |
| `repo` | string |  | Alias of repo_id.  |
| `model` | string |  | Alias of repo_id: a model id or a huggingface.co model URL.  |
| `repo_id` | string |  | Hub repository id `owner/name` (e.g. `meta-llama/Llama-3.1-8B-Instruct`), a legacy top-level name (e.g. `bert-base-uncased`), or a huggingface.co / hf.co URL. model, model_id, url, id, name and repo are aliases. Pass…  |
| `model_id` | string |  | Alias of repo_id.  |
| `revision` | string |  | Branch, tag or commit sha. When omitted, a revision in a pasted repository URL is used.  |
| `repo_type` | string |  | Repo type.  |

## Details

This API retrieves the README model or dataset card for a designated Hugging Face repository, including markdown body text, section headings, word counts, raw YAML front matter, parsed metadata, license terms, and gating status. It requires a repository identifier or URL, and optionally accepts a repository type and revision tag or commit hash.

### Use cases

- Extract YAML front matter and parsed tags to index model capabilities, architectures, and tasks.
- Retrieve the raw markdown documentation and section headings to display model cards in an internal tool.
- Verify licensing and gating access constraints before deploying or downloading a repository.
- Audit documentation changes across specific git tags, branches, or commit hashes using the revision parameter.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/card" \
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
| `repo_id` | string | No | Hub repository id `owner/name` (e.g. `meta-llama/Llama-3.1-8B-Instruct`), a legacy top-level name (e.g. `bert-base-uncased`), or a huggingface.co / hf.co URL. model, model_id, url, id, name and repo are aliases. Pass any one; when several are set they must name the same repository. A /datasets/ URL selects repo_type dataset when repo_type is omitted. |
| `repo_type` | string | No | Repo type. |
| `revision` | string | No | Branch, tag or commit sha. When omitted, a revision in a pasted repository URL is used. |
| `url` | string | No | Alias of repo_id. A huggingface.co or hf.co model or dataset URL. A /tree, /blob or /resolve revision is used when revision is omitted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f09dda9fde6fcdacabb083b197c6b787efe1eaa00adc799518c43a46f3c548f7",
      "capability": "hub/card",
      "error": {
        "code": "missing_option",
        "message": "hub/card requires one of repo_id or model or model_id or url or id or name or repo.",
        "status": 400
      },
      "feedbackRef": "aV-z4nRaoSP",
      "feedbackToken": "v1.WyJmMDlkZGE5ZmRlNmZjZGFjYWJiMDgzYjE5N2M2Yjc4N2VmZTFlYWEwMGFkYzc5OTUxOGM0M2E0NmYzYzU0OGY3IiwiaHVnZ2luZ2ZhY2UtY28iLCJodWIvY2FyZCIsMTc5NzE2NzgyN10.enqDCLOEub...",
      "provider": "huggingface-co"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of execution result objects returned for the query. |
| `alexandria[].alexandriaId` | Unique hex-encoded identifier assigned to the specific API operation. |
| `alexandria[].capability` | Name of the service capability invoked, such as hub/card. |
| `alexandria[].error.code` | Machine-readable error string indicating the cause of a failure, such as missing_option. |
| `alexandria[].error.message` | Human-readable description explaining the error and any missing required parameters. |
| `alexandria[].error.status` | HTTP status code associated with the error response, such as 400. |
| `alexandria[].provider` | The upstream platform identifier associated with the request, such as huggingface-co. |

### Notes

- You must supply at least one identifier parameter from repo_id, model, model_id, url, id, name, or repo; if multiple are supplied, they must refer to the same repository.
- A full huggingface.co or hf.co URL containing /datasets/ sets repo_type to dataset automatically unless explicitly overridden.
- A specific branch, tag, or commit hash can be targeted via revision or directly within a /tree, /blob, or /resolve URL path.
- For structured repository metadata instead of the documentation card, see [huggingface/model](/apis/huggingface/model) or [huggingface/dataset](/apis/huggingface/dataset).
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/card.json`](../../../catalog/models/huggingface/card.json) · Store page: https://www.sandbase.ai/model/huggingface/card
