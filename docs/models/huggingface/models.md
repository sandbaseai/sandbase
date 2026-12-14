# Hugging Face Models API: pricing, parameters and code examples

`huggingface/models` · data API · Hugging Face · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search and list models by free text, author, task (pipeline tag), library, language, license and tags, sorted by downloads, likes, trending, last modified or created; up to 100 per page with an opaque cursor for the…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huggingface/models"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huggingface/models', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("huggingface/models", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "huggingface/models", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/huggingface/models` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort key; always descending.  |
| `tags` | array |  | Additional Hub tag filters, e.g. `arxiv:2312.15503`.  |
| `task` | string |  | Pipeline tag, e.g. `text-generation`, `text-classification`, `automatic-speech-recognition`.  |
| `limit` | number |  | Limit.  |
| `author` | string |  | Owner user or organization, e.g. `openai`.  |
| `cursor` | string |  | Opaque `next_cursor` from the previous page.  |
| `search` | string |  | Free-text match on the repository id.  |
| `library` | string |  | Library tag, e.g. `transformers`, `diffusers`, `sentence-transformers`.  |
| `license` | string |  | License identifier, e.g. `apache-2.0`, `mit`, `llama3.1`.  |
| `language` | string |  | Language code tag, e.g. `en`, `fr`.  |

## Details

This API searches and lists machine learning models hosted on the Hugging Face Hub. It accepts filters for author, task pipeline, library, language, license, free-text search, and tags, returning metadata including download counts, likes, and gating status. Results are sorted descending by metrics like downloads, likes, or update dates and paginated via a cursor.

### Use cases

- Find the most popular open-source models for a specific pipeline task like text-generation or sentence-similarity.
- Filter models compatible with a specific framework or library such as sentence-transformers or diffusers.
- Audit models published by a specific organization to monitor their usage, licenses, and update activity.
- Discover trending or newly released models that use permissive licenses like Apache 2.0 or MIT.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huggingface/models" \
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
| `library` | string | No | Library tag, e.g. `transformers`, `diffusers`, `sentence-transformers`. |
| `license` | string | No | License identifier, e.g. `apache-2.0`, `mit`, `llama3.1`. |
| `limit` | number | No | Limit. |
| `search` | string | No | Free-text match on the repository id. |
| `sort` | string | No | Sort key; always descending. |
| `tags` | array<string> | No | Additional Hub tag filters, e.g. `arxiv:2312.15503`. |
| `task` | string | No | Pipeline tag, e.g. `text-generation`, `text-classification`, `automatic-speech-recognition`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "has_more": true,
  "next_cursor": "eyIkb3IiOlt7ImRvd25sb2FkcyI6MTQ1MDM4MDMsIl9pZCI6eyIkZ3QiOiI2OTI2NTE0NDJkMjhkY2Q2MGQ2NzViODUifX0seyJkb3dubG9hZHMiOnsiJGx0IjoxNDUwMzgwM319LHsiZG93bmxvYWRzIjpud...",
  "observed_at_ms": 1797167828378,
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
      "author": "sentence-transformers",
      "base_models": [
        "nreimers/MiniLM-L6-H384-uncased"
      ],
      "created_at": "2022-03-02T23:29:05.000Z",
      "datasets": [
        "s2orc"
      ],
      "downloads_30d": 148364601,
      "downloads_all_time": 4417287221,
      "gated": false,
      "gated_mode": null,
      "id": "sentence-transformers/all-MiniLM-L6-v2",
      "languages": [
        "en"
      ],
      "last_modified": "2026-06-01T06:29:13.000Z",
      "library_name": "sentence-transformers",
      "license": "apache-2.0",
      "license_link": null,
      "license_name": null,
      "licenses": [
        "apache-2.0"
      ],
      "likes": 5914,
      "pipeline_tag": "sentence-similarity",
      "private": false,
      "tags": [
        "sentence-transformers"
      ],
      "trending_score": 34,
      "url": "https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2"
    }
  ],
  "source_url": "https://huggingface.co/api/models?sort=downloads&direction=-1&limit=20&expand=downloads&expand=downloadsAllTime&expand=likes&expand=cardData&expand=tags&expa..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of model records returned in the current response page. |
| `has_more` | Boolean flag indicating whether additional matching models are available on subsequent pages. |
| `next_cursor` | Opaque cursor string to pass into the cursor parameter to retrieve the next page of results. |
| `results[].id` | The unique repository identifier for the model, formatted as author/model-name. |
| `results[].pipeline_tag` | The machine learning task category associated with the model, such as sentence-similarity or automatic-speech-recognition. |
| `results[].downloads_30d` | Total count of model downloads recorded over the preceding 30 days. |
| `results[].downloads_all_time` | Total cumulative model download count across all time. |
| `results[].likes` | The total number of user likes received by the model repository. |
| `results[].gated` | Boolean indicating whether access to the model repository requires user agreement or approval. |
| `results[].last_modified` | ISO 8601 timestamp representing the last time the repository was updated. |

### Notes

- Pagination uses the opaque `next_cursor` string passed into the `cursor` parameter; page size can be set up to 100 via `limit`.
- Sort order is always descending based on the chosen `sort` key, such as downloads, likes, trending, or creation date.
- To retrieve full details or README metadata for an individual model found here, use [huggingface/model](/apis/huggingface/model) or [huggingface/card](/apis/huggingface/card).
- Data comes from Hugging Face and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huggingface/models.json`](../../../catalog/models/huggingface/models.json) · Store page: https://www.sandbase.ai/model/huggingface/models
