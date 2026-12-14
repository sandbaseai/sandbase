# Hugging Face Card API: pricing, parameters and code examples

`huggingface/card` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The README model or dataset card of one repository at a revision: raw YAML front matter, markdown body, section headings, word count and the Hub's parsed card data, plus license and gating.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves the README model or dataset card for a specified Hugging Face repository at a given revision. It returns the raw YAML front matter, the parsed markdown body, structured metadata, section outlines, and access controls like gating and licensing. Requests require a repository identifier or URL, with optional parameters for repo type and git revision.

### Use cases

- Extract structured metadata such as training datasets and supported languages directly from model cards.
- Inspect repository licensing and gating status before downloading or integrating models into pipelines.
- Parse markdown content and section headers to index documentation or display summaries in internal tools.
- Verify whether a specific branch or commit revision contains an active README documentation file.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/card" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"repo_id": "google-bert/bert-base-uncased"}'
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
  "body": "# BERT base model (uncased)\n\nPretrained model on English language using a masked language modeling (MLM) objective. It was introduced in\n[this paper](https:/...",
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
  "front_matter": "language: en\ntags:\n- exbert\nlicense: apache-2.0\ndatasets:\n- bookcorpus\n- wikipedia",
  "gated": false,
  "gated_mode": null,
  "has_card": true,
  "last_modified": "2024-02-19T11:06:12.000Z",
  "license": "apache-2.0",
  "observed_at_ms": 1797262644313,
  "repo_id": "google-bert/bert-base-uncased",
  "repo_type": "model",
  "requested_repo_id": "google-bert/bert-base-uncased",
  "revision": "main",
  "sections": [
    {
      "level": 1,
      "title": "BERT base model (uncased)"
    }
  ],
  "source_url": "https://huggingface.co/google-bert/bert-base-uncased/resolve/main/README.md",
  "url": "https://huggingface.co/google-bert/bert-base-uncased",
  "word_count": 1357
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_card` | Boolean indicating whether the specified repository and revision contains a README card. |
| `body` | The full raw markdown text content of the README card. |
| `front_matter` | The raw unparsed YAML header string located at the top of the README file. |
| `card_data` | Parsed key-value object of the card's front matter, including attributes like language, license, and dataset tags. |
| `license` | The identifier for the repository license, such as apache-2.0. |
| `gated` | Boolean indicating whether the repository requires user agreement or approval before access is granted. |
| `sections[].title` | The heading text for a section parsed from the markdown body. |
| `sections[].level` | The markdown heading depth level for the section, represented as an integer (e.g., 1 for H1, 2 for H2). |
| `word_count` | Total number of words contained in the README card. |
| `last_modified` | ISO 8601 UTC timestamp recording when the README file was last updated. |

### Notes

- The repository can be specified using `repo_id`, a full URL via `url`, or aliases such as `id`, `model`, `model_id`, `name`, or `repo`.
- When providing a Hugging Face URL containing `/datasets/`, `repo_type` defaults to `dataset`; otherwise, it defaults to `model`.
- If a target repository does not contain a README, `has_card` returns `false` with null or empty content fields.
- For broader model-level metadata beyond the card documentation, query [huggingface/model](/apis/huggingface/model) or [huggingface/dataset](/apis/huggingface/dataset).
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/card.json`](../../../catalog/models/huggingface/card.json) · Store page: https://www.sandbase.ai/model/huggingface/card
